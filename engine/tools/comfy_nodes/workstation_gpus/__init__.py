"""Workstation GPU placement for ComfyUI (no nodes of its own).

When ComfyUI has two or more cards, start-all.ps1 (or Prestige) sets WORKSTATION_COMFY_AUX_DEVICE to the CUDA index of
the second one. Parts around the diffusion model then load there, through ComfyUI's own loaders, so every workflow
(Prestige, the tool server, ComfyUI's own UI) leaves the main card to the diffusion model and the latents it works on.
Without the variable, or with one card, nothing changes.

WORKSTATION_COMFY_AUX_PARTS picks the parts (comma-separated: text_encoder, vae, upscaler; default upscaler).

Text encoders go to the second card only when they fit there whole, measured as each one loads: the size of its weights
against that card's free memory, with room to spare. ComfyUI's dynamic VRAM ran out of memory streaming LTX-2.5's 15 GB
Gemma encoder onto a 6 GB card; one that doesn't fit stays on the main card as before. On two RTX 3060s a 5 GB encoder
(FLUX 3, Fibo) or the 6 GB umT5 (Wan) moves; LTX-2.5's, Ming's and MiniMax-H3's (13-20 GB) stay.

A text encoder bigger than the main card (Ming-Image's 18 GB Ling, MiniMax-H3's 14.6 GB Qwen3-VL, LTX-2.5's 15.4 GB
Gemma on a 12 GB card) loads with ComfyUI's older estimate-based loader, which keeps part of it in system RAM and moves
layers over as they run. ComfyUI 0.48's dynamic VRAM failed on Ming's and H3's with "HostBuffer.read_file_slice failed"
and a CUDA out-of-memory error, then crashed the process (LTX's loaded either way). With a second card, such an
encoder loads there (the part that fits), so the main card is empty for the diffusion model: MiniMax-H3's left 9 GB on
the main card after encoding, and its 21 GB video model then failed to load the same way. This loads in any ComfyUI with two cards or one, so it's on
whenever this node is.
"""
import logging
import os

import torch

import comfy.model_management as mm

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

log = logging.getLogger("workstation_gpus")
_aux = os.environ.get("WORKSTATION_COMFY_AUX_DEVICE", "").strip()
_parts = {p.strip() for p in os.environ.get("WORKSTATION_COMFY_AUX_PARTS", "upscaler").split(",") if p.strip()}

GB = 1024 ** 3
# Left free on the second card beside a text encoder: its activations while it encodes, and CUDA's own buffers.
TEXT_ENCODER_MARGIN = 1.5 * GB
# A text encoder this many times bigger than the main card's memory skips dynamic VRAM (see above).
# WORKSTATION_COMFY_TE_CLASSIC sets the ratio; "off" leaves every text encoder to ComfyUI.
_classic = os.environ.get("WORKSTATION_COMFY_TE_CLASSIC", "").strip().lower()
CLASSIC_LOAD_RATIO = float("inf") if _classic in ("off", "0", "false") else float(_classic) if _classic.replace(".", "", 1).isdigit() else 1.0


def _patch_upscaler(dev):
    # The LTX latent upscaler's loader puts the model on the main card; move its load device after loading.
    from comfy_extras import nodes_hunyuan

    loader = nodes_hunyuan.LatentUpscaleModelLoader
    original = loader.execute.__func__

    def execute(cls, *args, **kwargs):
        out = original(cls, *args, **kwargs)
        result = out.result if hasattr(out, "result") else out
        if result and hasattr(result[0], "load_device"):
            result[0].load_device = dev
        return out

    loader.execute = classmethod(execute)


def _weights_bytes(state_dict, parameters):
    """How many bytes a text encoder's weights take, as stored (int8 and other quantized files count as they are)."""
    total = 0
    for sd in state_dict if isinstance(state_dict, (list, tuple)) else [state_dict]:
        for t in (sd or {}).values():
            try:
                total += t.numel() * t.element_size()
            except Exception:  # a quantized tensor type without these: fall back on the parameter count
                return parameters * 2
    return total or parameters * 2


def text_encoder_fits(size, free, margin=TEXT_ENCODER_MARGIN):
    return size > 0 and size + margin <= free


def too_big_for_dynamic(size, card_total, ratio=CLASSIC_LOAD_RATIO):
    return card_total > 0 and size > card_total * ratio


def _patch_text_encoders(aux):
    # ComfyUI picks a text encoder's card in CLIP.__init__ (model_options["load_device"], else text_encoder_device()),
    # and its loader with disable_dynamic. aux is the second card, or None with one card.
    import comfy.sd

    original = comfy.sd.CLIP.__init__

    def __init__(self, *args, **kwargs):
        options = kwargs.get("model_options") or {}
        size = _weights_bytes(kwargs.get("state_dict") or [], kwargs.get("parameters") or 0)
        try:
            main_total = torch.cuda.get_device_properties(mm.get_torch_device()).total_memory
        except Exception:
            main_total = 0
        if size and too_big_for_dynamic(size, main_total) and not kwargs.get("disable_dynamic"):
            kwargs["disable_dynamic"] = True
            where = "the main card"
            if aux is not None and "load_device" not in options:
                kwargs["model_options"] = {**options, "load_device": aux}
                where = str(aux)
            log.info("workstation_gpus: text encoder (%.1f GB) is bigger than the main card (%.1f GB): estimate-based "
                     "loading on %s, the rest in system RAM", size / GB, main_total / GB, where)
        elif aux is not None and "load_device" not in options:
            dev = aux
            try:
                free = torch.cuda.mem_get_info(dev)[0]
            except Exception:
                free = 0
            if text_encoder_fits(size, free):
                kwargs["model_options"] = {**options, "load_device": dev}
                log.info("workstation_gpus: text encoder (%.1f GB) on %s, %.1f GB free there", size / GB, dev, free / GB)
            else:
                log.info("workstation_gpus: text encoder (%.1f GB) stays on the main card: %.1f GB free on %s",
                         size / GB, free / GB, dev)
        original(self, *args, **kwargs)

    comfy.sd.CLIP.__init__ = __init__


_two_cards = _aux.isdigit() and torch.cuda.is_available() and torch.cuda.device_count() > int(_aux) > 0
if torch.cuda.is_available():
    try:
        _patch_text_encoders(torch.device("cuda", int(_aux)) if _two_cards and "text_encoder" in _parts else None)
    except Exception as e:  # a changed CLIP class: text encoders load as ComfyUI decides
        _parts.discard("text_encoder")
        log.warning("workstation_gpus: couldn't patch text encoder loading: %s", e)

if _two_cards:
    aux = torch.device("cuda", int(_aux))
    if "vae" in _parts:
        mm.vae_device = lambda: aux
    if "upscaler" in _parts:
        try:
            _patch_upscaler(aux)
        except Exception as e:  # a ComfyUI without the LTX upscaler, or a changed loader: leave it on the main card
            _parts.discard("upscaler")
            log.warning("workstation_gpus: couldn't move the latent upscaler: %s", e)
    log.info("workstation_gpus: %s on %s (%s); the main card %s keeps the diffusion model",
             ", ".join(sorted(_parts)), aux, torch.cuda.get_device_name(aux), torch.cuda.get_device_name(mm.get_torch_device()))
elif _aux:
    log.info("workstation_gpus: WORKSTATION_COMFY_AUX_DEVICE=%s but ComfyUI sees %d card(s); nothing moved",
             _aux, torch.cuda.device_count() if torch.cuda.is_available() else 0)
