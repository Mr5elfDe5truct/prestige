<p align="center">
  <img src="docs/banner.png" alt="Prestige by R.G. Studios: Creating the world around you" width="100%">
</p>

<p align="center">
  <a href="https://github.com/Mr5elfDe5truct/prestige/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/Mr5elfDe5truct/prestige?style=for-the-badge&color=d6202b&label=release"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-d9a441?style=for-the-badge"></a>
  <img alt="Windows 11" src="https://img.shields.io/badge/Windows%2011-native-0078D4?style=for-the-badge&logo=windows11&logoColor=white">
  <img alt="100% local" src="https://img.shields.io/badge/100%25%20local-offline-1a1111?style=for-the-badge&labelColor=d6202b">
  <a href="https://github.com/sponsors/Mr5elfDe5truct"><img alt="Sponsor" src="https://img.shields.io/badge/sponsor-%E2%9D%A4-ea4aaa?style=for-the-badge&logo=githubsponsors&logoColor=white"></a>
  <br>
  <img alt="Tauri 2" src="https://img.shields.io/badge/Tauri-2-24C8DB?style=flat-square&logo=tauri&logoColor=white">
  <img alt="Rust" src="https://img.shields.io/badge/Rust-native-CE422B?style=flat-square&logo=rust&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-UI-3178C6?style=flat-square&logo=typescript&logoColor=white">
  <img alt="Ollama" src="https://img.shields.io/badge/Ollama-models-0f0a0a?style=flat-square&logo=ollama">
  <img alt="llama.cpp" src="https://img.shields.io/badge/llama.cpp-router-0f0a0a?style=flat-square">
  <img alt="ComfyUI" src="https://img.shields.io/badge/ComfyUI-images%2C%20video%20%2B%20songs-0f0a0a?style=flat-square">
  <img alt="Kokoro" src="https://img.shields.io/badge/Kokoro-voice-0f0a0a?style=flat-square">
  <img alt="Whisper" src="https://img.shields.io/badge/Whisper-speech%20to%20text-0f0a0a?style=flat-square">
  <img alt="NVIDIA RTX 3060 12 GB" src="https://img.shields.io/badge/GPU-RTX%203060%2012%20GB-76B900?style=flat-square&logo=nvidia&logoColor=white">
</p>

<p align="center">
  <b>Your own AI, in a top hat.</b><br>
  A desktop app that chats, talks back, sees through your webcam and makes images, videos and songs,<br>
  and runs entirely on your PC. No accounts, no cloud, no subscriptions.<br>
  <b>One installer:</b> Prestige sets up its own AI engines and models, then starts and stops them for you.
</p>

---

## 🌟 Feature highlights

<table>
  <tr>
    <td width="50%"><img src="docs/highlights/images-in-chat.jpg" alt="Images in chat: type /image and Qwen-Image paints it in the conversation"></td>
    <td width="50%"><img src="docs/highlights/deep-research.jpg" alt="Deep Research: plans searches, reads the pages, cites every fact"></td>
  </tr>
  <tr>
    <td><img src="docs/highlights/storyboard.jpg" alt="Storyboard: a song and every shot planned before anything renders"></td>
    <td><img src="docs/highlights/click-to-select.jpg" alt="Click to select: SAM 3.1 outlines it from one click"></td>
  </tr>
  <tr>
    <td><img src="docs/highlights/styles.jpg" alt="Eleven styles: Molded, Classic and nine living styles"></td>
    <td><img src="docs/highlights/system.jpg" alt="System: load, VRAM, temperature and power for every card"></td>
  </tr>
  <tr>
    <td><img src="docs/highlights/setup.jpg" alt="Sets itself up: one installer fetches the engines, models and tools"></td>
    <td><img src="docs/highlights/memory.jpg" alt="Remembers you: facts you share are kept on your PC and used in every chat"></td>
  </tr>
</table>

## ✨ Made in Prestige

Everything below was made on the reference PC (RTX 3060 12 GB) from inside the app.

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/dragon.jpg" alt="Z-Image-Turbo render: a red and gold dragon coiled around a graphics card" width="100%"><br>
      <b>Studio → Image</b> · Z-Image-Turbo<br>
      <sub>"a red and gold dragon coiled around a glowing graphics card…" · 1024², about 45 s</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/animate-dragon.gif" alt="Wan 2.2 animation of the dragon render" width="100%"><br>
      <b>Studio → Animate</b> · Wan 2.2 image-to-video<br>
      <sub>the same image, brought to life · 5 s, about 11 min</sub>
    </td>
  </tr>
</table>

## 🎩 What it does

| | Feature | How |
|---|---|---|
| 💬 | **Chat with every local model** | Streaming from Ollama and the llama.cpp router, a model switcher with roles (Main · Deep thinker · Fast · Vision · General · Code), tokens per second on every reply, history saved on your PC |
| 📚 | **Chat with your files** | Drop PDFs, Word documents, notes or a whole folder into the chat (or the paperclip, or the **Knowledge** book at the top) and ask about them: answers cite the file and page they came from (*[report.pdf, p. 14]*), and each citation opens the file. Files are read on your PC, cut into passages and embedded by Qwen3-Embedding 0.6B in Ollama (one click to get it, 0.6 GB); the vectors stay in Prestige's app data folder. Files dropped into a chat belong to it; **Use my files in every chat** also brings in close matches from everything in Knowledge, and tool-capable models can search further with the **Your files** tool. Reads PDF (text, not scans), .docx, text, Markdown, HTML, CSV, JSON and code |
| 🔬 | **Deep Research** | Type `/research` and a question (or click the magnifier in the message box) and the current model researches it on the web: it plans 3–5 searches, reads the best pages (no more than two per site) and takes notes on each, looks for gaps and searches once more, then writes a report that cites every fact as [1], [2]… with the sources linked at the end. Every search and page shows as a step you can open to see its notes. A few minutes per report; uses the workstation's DuckDuckGo search and page fetching, so nothing but the searches leaves your PC |
| 🧊 | **Picture to 3D** | Right-click any picture (in Studio or a chat) → **Make a 3D model**, or type `/3d` with a picture attached (or after making one): Pixal3D cuts out the subject, builds the shape in three passes and bakes PBR textures (colour, metal/roughness/AO and normal maps at 4096), and the textured .glb opens in the Canvas's 3D viewer (drag to turn, scroll to zoom), built into Prestige so it works offline. Models sit in the gallery with a 3D badge; right-click to open them in 3D Viewer or Blender, save a copy or delete. Measured on an RTX 3060 12 GB: 3 to 8 min a model (203 s for a simple axe, 468 s for a detailed dragon), 4.3 to 7.3 GB of VRAM, a 60 to 70 MB .glb. Needs the Workstation's `3d` pack. **Make a 3D splat** (the **Picture to 3D · splat** pack) makes a 3D Gaussian splat instead, with Speridlabs' **Idol** (Apache-2.0): 262,144 Gaussians, photo-real colour, the sides it never saw filled in, shown in the same viewer (drawn by Spark, MIT). A render goes in Idol's synthetic mode, a photo from outside in its real one. On an RTX 3060: ~2 min a picture (139 s with loading; ~105 s once warm), 6.2 GB of VRAM, a 17 MB .ply. Works best on one object. It needs a Hugging Face token whose account has accepted the DINOv3 and FLUX.2-dev licences (its image encoders; FLUX.2-dev's VAE is under FLUX's **non-commercial** licence, DINOv3 under Meta's), and the first one downloads 6.4 GB more |
| 🗣️ | **Talking characters** | Right-click any picture → **Make it talk…**, type what they should say and pick a voice (any Kokoro voice, or a VoxCPM2 one, cloned voices too), or give it a recording of your own; or in chat type `/talk` and a line, and the character you're talking to (its face and voice), the attached picture or the last one made says it. A character's **Make a talking video…** button does the same. InfiniteTalk (MeiGen) lip-syncs the face to the speech on Wan 2.1 14B, with blinks and natural head movement, one 3.2 s part at a time, each carrying on from the last so the seams don't show. Measured on an RTX 3060 12 GB at 448×640: ~4.5 min per 3 s of speech (3.2 s in 264 s, 8 s in 774 s), 10.1 GB of VRAM at most; up to 30 s of speech. Needs the Workstation's `talk` pack |
| 🎯 | **Click to select** | Right-click a picture → **Select to change or cut out…** (or pick **Select** in Paint to change): click on something and SAM 3.1 outlines it in ~1.5 s (5 s for the first one while it loads); click more of it to add, Shift-click to leave a part out, Ctrl-click to select something else too, or type what to select (*the car*, *all the people*). Then say what should be there, **Remove it** (the background behind it is drawn in) or **Cut out** (a transparent PNG). **Remove background** on any picture cuts the subject out in ~2 s (BiRefNet). On a video, **Cut out a subject…** tracks what you name through every frame and turns the rest green, with the sound kept, ready to key out in any editor (8 s of video in ~2 min, 4 GB of VRAM). Needs the Workstation's `select` pack |
| 🎬 | **Director** | One prompt becomes a short music video: `/director a fox driving through a neon city at night` (or `/mv`, or *"make me a music video about…"*). The chat model writes the song and plans the shots, with the main subject described once and put in front of every shot so it looks the same throughout; ACE-Step sings the song, LTX-2.5 renders a 5 s shot for every 5 s of it, Whisper times the lyrics, and ffmpeg joins it all with the lyrics burned in as subtitles. 15 to 60 s (30 s unless you say), *draft* for quicker shots, *no subtitles* to leave them off. Each step shows in the reply as it's done, and the video lands in the gallery. Only models the Workstation already has, one at a time. Measured on an RTX 3060 12 GB: 20 s in 18 min (4 shots), a 15 s draft in 9.5 min |
| 🎞️ | **Storyboard** | The Director, with a say before anything is rendered: Studio's **Storyboard** mode (or the storyboard button under the chat box, or `/storyboard a fox driving through a neon city at night`) plans the song and the shots the same way, then opens them as a board. Change the title, the music style, the lyrics and the look every shot shares; each 5 s shot is a card with its action and a frame the image model draws for it (3:2, at 1152×768), drawn straight away and one by one. Edit a shot's text and **Redraw frame**, add, remove or reorder shots (3 to 12, so 15 to 60 s), or click a frame to see it larger. **Render the video** makes the song, starts each shot on its frame with LTX-2.5 image-to-video (text-to-video for a shot without one), and joins it all with the lyrics as subtitles, in the chat like `/director`. *Draft* and *Lyrics as subtitles* are on the board. The board is kept: `/storyboard` alone opens it again |
| 🎞 | **Film** | A short film or a music video made like an editor's project, in Studio's **Film** tab (type an idea and **New film**, or open one of your films from the list). **Cast**: your Characters (face and voice) or any picture as a cast member with a name. **Plan**: the chat model writes the shots, who's in each, what happens and what's said (up to 3 minutes; or, for a music video, the Director's song and 5 s shots), all of it editable. **Shots**: a card per shot. Draw its frame (Qwen-Image puts the cast member from their picture in the scene), **Shoot** or **Retake** it (LTX-2.5 with sound, a new seed each time), or make a **Long take** (Wan 2.2 SVI). **Swap** a cast member into the take or into a clip of your own (SCAIL-2), **Upscale** to 1080p (SeedVR2), add **Sound** (LTX-2.3 Foley) or **Lip-sync** a close-up (InfiniteTalk). Every result is kept as a take, and you pick the one the film uses. **Timeline**: the takes in order with title cards; trim each clip, cut or crossfade into it, set its sound, and drag to reorder. Dialogue is spoken in each cast member's voice (Kokoro or VoxCPM2), with an optional music bed. **Send back** opens a clip's shot, and a new take lands in the same place. **Export MP4** cuts it with ffmpeg into the gallery. Renders go through the render queue one at a time, with the chat model unloaded first. Each film is saved on its own. |
| 🔍 | **Upscale and enhance** | Right-click a picture → **Upscale to 1080p** or **Upscale to 4K**, or a video → **Upscale to 1080p** (also one button in the viewer): SeedVR2 redraws it sharper, with real detail rather than a blur, as a new file next to the original. Pictures use the 7B model (to 4K in ~15–20 s, 10.6 GB of VRAM at most), videos the 3B a few frames at a time so they stay steady (~2 min per second of video at 1080p, 7 GB). Tiled so 4K fits a 12 GB card. Needs the Workstation's `upscale` pack. **Kandinsky ImageSR 2.0** (Kandinsky Lab, MIT) can upscale pictures instead, with sharper detail: set **Upscale pictures with** in the image settings (a 1024² picture to 2048² in ~40 s on an RTX 3060; needs the `Upscale · Kandinsky` pack, 4.2 GB). **Redraw at 4 MP** or **Redraw at 8 MP** (same menu) has Qwen-Image-2.1 with the Restore LoRA redraw the picture a tile at a time (ausboss's Tiled Upscale), inventing fine detail rather than sharpening what's there: from 1 MP, ~1 min to 4 MP on Fast (5 min at Quality) and ~4 min to 8 MP (9.5 min) on an RTX 3060 |
| 📸 | **Reshoot and dress up** | Right-click a picture → **New camera angle…**: pick where the camera goes (12 directions around the subject, four heights, a close-up, or all four sides at once) and Qwen-Image-2.1 with the Multiple-Angles LoRA reshoots the same subject from there (~2 min a view; side, back and high views turn furthest). **Try on outfit…**: choose a picture of an outfit (someone wearing it, a flat lay or a product shot) and the Outfit Swap LoRA dresses the person in it, with their face, pose and the background left as they were (~3 min). Both need the Reshoot pack (0.7 GB) on top of Images |
| ⚡ | **Fast edits and Restore photo** | Edits, Paint to change, Restore photo and chat's `/edit` have a **Speed** setting: **Fast** (the default) adds lightx2v's Lightning LoRA and renders in 4 steps instead of 20–25, and Reference's **Turbo** pick uses it too, on the same model as everything else. On an RTX 3060 a 1024×576 edit's sampling took 19 s instead of 93 s (~30 s instead of ~105 s in all), peaking at 7–9.4 GB. New camera angle and Try on outfit keep their own steps (Lightning stopped the camera turning and let the outfit swap move the person). **Restore photo…** (right-click a picture) redraws a small, compressed, blurry or worn photo at about 2 megapixels with ausboss's Restore LoRA, keeping the people and framing: pick *small or compressed*, *blurry* (the LoRA at 0.5) or *an old print*; ~1.5 min Fast, ~4.5 min at Quality. Lightning comes with Images, Restore with the Reshoot pack |
| 🖋️ | **Make it manga** | Right-click a picture → **Make it manga**: Qwen-Image-2.1 redraws it as an inked black-and-white panel (paper, tone and solid black decided by what things are, not how bright they are), then ashukae's MangaScreen prints it with a real 45° screentone and frames it as a panel, at about 2 megapixels. ~1.5 min with Fast (Lightning: 40 s of sampling, 90 s in all on an RTX 3060), ~4 min at Quality; up to 10.3 GB of VRAM. Needs Images; the nodes come with the Workstation |
| 🅼 | **MOSS-Image and layouts** | A second picture model for text to image: click Studio's model chip until it says **MOSS-Image** (chat's `/image` uses the same pick). OpenMOSS's MOSS-Image (Apache-2.0) with lodestones' 8-step LoRA draws a 1024² picture in ~15 s on an RTX 3060 (8.1 GB of VRAM) and is good with lettering. **▦ Layout** lets you drag boxes on a blank canvas for where text, things and people go, with the words for text boxes; your prompt describes the whole picture. **Kromoss** (more natural people, weaker lettering) can be picked in its settings. **Edits on MOSS-Image:** set **Edit with** to MOSS-Image in the image settings and Edit, Paint to change, layout edits, Reference and chat's `/edit` run on it with chinoll's Moss-Image-Edit LoRA (uncensored; ~13 s Fast, ~70 s Quality for a 1024² edit). An edit can take a second picture from the Reference slot (or up to three attached in chat: "put the hat from image 2 on her"). A layout's reference is still placed by Qwen-Image. MOSS edits need a ComfyUI newer than 0.42.5. **See-through pictures:** set the image settings' **Background** to **Transparent** and Studio (and chat's `/image`) draws one subject on nothing with paralaif's MOSS-Image Alpha LoRA and an RGBA VAE: a PNG with real, partial transparency (glass, chrome, wings) in ~12 s. That LoRA is a proof of concept for non-commercial research and evaluation only. Needs ComfyUI 0.42 or newer and the MOSS-Image pack (14.9 GB; Kromoss 6.6 GB more) |
| 🅼 | **Ming-Image 0.2** | A third picture model for text to image, on the same model chip: inclusionAI's Ming-Image-0.2 Design (MIT), the top open picture model on Artificial Analysis' leaderboard in December 2026, best at posters, layouts and lettering. 12 steps: ~20 s a 1024² picture on an RTX 3060 once loaded, 36 s from cold. Its 18 GB text encoder doesn't fit a 12 GB card, so it loads partly into system RAM (on the second card's VRAM with two cards). Needs ComfyUI 0.48 or newer and the Ming-Image pack (25.9 GB) |
| ⚡ | **FLUX 3 Klein** | Another picture model on the model chip: Black Forest Labs' FLUX 3 Image Klein, small enough that it and its text encoder fit one 12 GB card, good with photos. FLUX Kommunity License: free for non-commercial use, and commercially under US$5M a year in revenue; your pictures aren't restricted. Gated: accept its licence on its Hugging Face page once, and Packs downloads it with your Hugging Face token. Needs ComfyUI 0.48 or newer and the FLUX 3 Klein pack (11 GB) |
| 🔓 | **Qwen-Image Omni** | An optional uncensored model for Qwen-Image Turbo pictures: set **Uncensored model** to Omni in the image settings. ChatR Labs' fine-tune of Qwen-Image-2.1 with its 8-step Turbo LoRA, as fast as the default (~22 s a picture on an RTX 3060). Its makers measure it following adult prompts a little better; on everyday photos it wasn't better than the default Qwen-Image-2.1 + uncensored LoRA and can add adult touches you didn't ask for, so the LoRA stays the default. Quality pictures and edits keep the LoRA. Qwen Research License: non-commercial use only. Needs the Qwen-Image Omni pack (7.9 GB) |
| ✂️ | **Cut a person out of a video** | Right-click a video → **Cut out a person…**: click them on the first frame (or type *the woman*, SAM 3.1 selects them), then pick what to make: a **transparent WebM**, **PNG frames** with transparency, a **green-screen MP4**, or the person on a **new background** picture or video (a video loops). MatAnyone2 follows them through every frame, hair included, and the sound is kept; a white-on-black matte video is saved too. An 8 s 448×640 clip took ~25 s to matte on an RTX 3060 (2.5 GB of VRAM) and ~15 s more for the WebM. Needs the Video matting pack; MatAnyone2 is free for non-commercial use only (NTU S-Lab License 1.0) |
| 🎭 | **Swap a character** | In Studio's **Film** tab click the **⇆ Swap** chip (or **⇆ Swap a character** in Video mode, or right-click a video → **Swap a character…**): the Swap panel has two big boxes, **Video** on the left and **Person** on the right. Drop a video and a picture into them from Explorer or the Renders gallery, paste them, or click a box to choose a file; the Person box can also take a saved Character's face. Dropping a gallery video on the create bar opens the panel with it. Say who to replace (*person* unless you say, e.g. *the woman in red*), and Z.ai's SCAIL-2 puts the character in their place, moving as they did, with everyone else and the sound left as they were. SAM 3.1 finds who's replaced (the biggest one if several match) and BiRefNet cuts the character out of the picture; a full-body picture works best. It works 81 frames at a time, each part carrying on from the last with its colours matched, at the video's own frame rate, up to 20 s. **Swap** queues it in the render queue (the chat model is unloaded first) and the result lands in Renders; **Add to “film”** then puts it at the end of your open (or latest) film as a new shot. Measured on an RTX 3060 12 GB at 768×512 (the desktop on the same card): a 5 s clip in ~12 min at **Draft** (4 steps), ~18 min at **Standard** (8), 10.9 GB of VRAM at most and ~25 GB of system RAM; the model is read again for every 3.4 s part, so keep it on an SSD (its own `scail2` folder can be a junction). Needs the Swap a character pack (29.1 GB; 19.1 GB of it new if you have the Talking and Select packs) and ComfyUI 0.42 or newer |
| 🧠 | **Learns from chats** | In **Memory**, *Learn from chats* picks a memory writer: once a chat has been quiet for 45 s it reads what you said (not what the model said) and adds, updates or removes facts, the way Mem0 writes memory. **Hy-Memory-30B-A3B** (Tencent, made for exactly this; the Hy-Memory pack, 18 GB) runs in llama.cpp's router with most experts in RAM, ~30 s for a few exchanges the first time and ~15 s after (~18 tok/s, 10.4 GB peak on an RTX 3060 with ~1.9 GB already in use); or the chat model you're using does it. A new message stops it. Learned facts are given to replies when they're relevant and marked *learned from a chat* |
| 🎭 | **Audio drama and podcasts** | `/drama` (or `/podcast`) and what it's about: the chat model writes a short play or podcast for up to 16 voices, with cues like *[laughs]*, *[sighs]* and *[whispering]*; a card gives each character one of your saved or cloned voices (or Drama 3's own), lets you change the script, and offers an ACE-Step music bed. Fish Audio's **Drama 3** (via audio.cpp, Q2 experts kept on disk with a 64-expert cache) performs it all in one pass and one MP3 lands in the chat and the gallery. On an RTX 3060 + 32 GB RAM: ~5 s of work per second of speech (a 24 s scene took 2 min, ~4.5 min with the music bed), 10–11.4 GB of VRAM and ~10 GB of RAM. Needs the Audio drama pack (18 GB); Drama 3 is under the Fish Audio Community License: clone a real person's voice only with their consent |
| 🗣️ | **Talk over it** | In a Live call, talking over Prestige lowers its voice at once; if you keep going (or say more than a word or two) it stops and listens, and a "mm-hm", "yeah" or "right" lets it carry on where it was. With the Turn-taking pack, **TYGER** (NineNineSix: Nemotron 3.5 streaming ASR and a turn-taking model) hears both sides of the call and tells a real interruption from a backchannel, and waits through your pauses until you've finished. It runs in the voice server (~55 ms every 320 ms, ~4.3 GB of VRAM, loaded in the background once a call starts, when the voice card has room: with a Kokoro voice, not next to VoxCPM2). English |
| 🔎 | **Search everything** | The magnifier at the top (or Ctrl+Shift+F) finds anything by meaning, in your own words: *the dragon in the rain*, *a sad acoustic song*, *how do I put ComfyUI on the second GPU*. EmbeddingGemma 2 reads pictures and video frames by what they show (not only their prompts), songs by style and lyrics, your chats and your Knowledge files into one index, and each result opens where it lives. The first index of ~200 renders took about a minute on an RTX 2060; after that, only what's new is read. Needs the Search pack (0.9 GB, ~1.2 GB of VRAM) and llama.cpp b11452 or newer |
| 📄 | **Read any document** | Right-click a picture → **Read the text**: Unlimited-OCR (Baidu) turns a photo or scan of a page into Markdown with its headings and tables, to copy or add to Knowledge (a page in 1–3 s once loaded; ~45 s the first time while llama.cpp loads it). Knowledge also reads scanned PDFs and photos of pages with it, so chats can answer from them. Needs the Read documents pack (2.8 GB, ~5 GB of VRAM while it reads). The **Read whole documents** pack adds **Unlimited-OCR-2** (Baidu, MIT): Knowledge then reads a scanned PDF's pages together, and Read the text gets **Read again, carefully**. It's far better on a full page of text (98.7% of a dense test page's words, where the first one got stuck repeating itself at 7.7%) but slower: on an RTX 3060 a short page takes ~20 s and a full one ~90 s, plus ~15 s to load, with ~7.3 GB of VRAM (10.5 GB download, its own Python environment) |
| ✍️ | **Make it sound human** | The pen beside a reply's speaker rewrites it so it reads like a person wrote it, shown under the reply to copy; the pen under the chat box rewrites what you've typed or pasted (an email, a post), and Ctrl+Z puts yours back. humanizer 12B (a Gemma 4 fine-tune) keeps every fact, number, date and name, and long text is rewritten a few paragraphs at a time. A paragraph takes ~7–10 s on an RTX 3060 (~30 s the first time while it loads). Needs the Humanizer pack (7.6 GB) |
| 🌐 | **Translate** | The globe under the chat box translates what's typed there (or anything pasted) into any of 150 languages, to copy or put back in the chat box; right-click a picture → **Translate the text…** to translate a sign, a menu or a screenshot straight from the picture. Index-Translate 35B-A3B runs like the Main model, with most of its experts in system RAM. Needs the Translate pack (22 GB) |
| ✦ | **Teach it a face or style** | In Studio's Image mode, **✦ Teach a face or style**: give it 10–30 photos of someone (or a character, a pet, a thing), or of a look, pick them on the PC or select them in the gallery first, and Fizgig trains a Qwen-Image-2.1 LoRA on this PC: it captions each photo with Qwen3-VL, then trains with its own presets and training adapter. Pick the result under **Your LoRA** in the image settings and its word goes into the prompt by itself. On an RTX 3060 it trains in 4-bit at ~7 GB, ~7 s a step (20 photos × 30 rounds ≈ 75 min). The first setup downloads Fizgig and the full Qwen-Image-2.1 model it trains on (~57 GB) |
| 🔥 | **Laser files** | Right-click a picture → **Make a laser file…** (or **Laser…** in the viewer) to get a file for a laser engraver or cutter at the size it'll be on the material: **Engrave photo** dithers it to dots (Jarvis, Floyd–Steinberg, Atkinson or ordered, or plain grayscale for lasers that vary power), **Engrave line art** makes it pure black and white at a threshold, both as a PNG with its DPI written in so LightBurn, xTool Creative Space or LaserGRBL import it at the right size (254 DPI, 10 lines/mm, by default; 169 to 600). **Cut / score** traces the dark shapes into an SVG in millimetres, as hairline red cut lines or filled shapes, with specks left out and curves smoothed. Width in mm, brightness, contrast, **Invert** for slate, dark anodized aluminium and stamps, **Mirror** for the back of glass or acrylic, and a live preview (actual pixels if you like). `/laser a celtic knot coaster` in chat draws a design made to engrave (bold black line art on white) and opens it there. Runs on the canvas: instant, no model needed |
| 🔎 | **Zoom** | The mouse wheel zooms the render viewer, Paint to change and the Laser preview around the pointer (up to 800%), or use the bar under the picture: a slider, − and +, and Fit. Zoomed in, drag to look around (the middle button in Paint to change, where the left one paints), or double-click the viewer to fit. While any window is open in front (Settings, the viewer, a storyboard, a dialog), the wheel scrolls only that window, never the page behind it |
| 🎧 | **Transcribe** | Drop a recording or a video into a chat (or the paperclip, or type `/transcribe` to pick one): Phonon-2 writes down every word on the CPU and Nemotron 3 Diarization tells up to eight speakers apart on the GPU, then the chat model writes an overview, key points, decisions and action items, with the full transcript (speaker and time on every turn) folded underneath. Ask about it afterwards ("what did Speaker 3 promise?"). Measured: a 1:42 three-person MP4 in 13 s, plus ~45 s for the summary with Qwen3.6 35B. English only. **Settings → Live calls listen with Phonon-2** swaps Whisper for it in Live calls (~0.3 s a turn, and no VRAM). Needs the Workstation's `transcribe` pack |
| ⏰ | **Missions** | Jobs Prestige runs on a schedule while it's open (the clock button at the top): a prompt for a chat model with tools, or a Deep Research question, daily at a time (on the days you pick) or every few hours, with whichever model you choose. Nobody is there to say "Allow?", so only read-only tools run (web search and pages, the Reddit / Hugging Face / GitHub scout, past chats, your files) and the rest are declined, with the model saying what it would have done. Each result is saved as a chat (*Mission · name · date*) and Windows tells you when it's ready. **Catch up** runs a mission once when Prestige opens if it was closed at its time; otherwise that run is skipped. Templates: a daily r/LocalLLaMA + Hugging Face briefing (about 2 min with Qwen3.6 35B), morning news on a topic (Deep Research, ~7 min) and weekly GitHub projects to watch. A mission waits for a reply that's running, and runs one at a time |
| 🖱️ | **Do it for me** | Type `/do` and a task (or click the pointer in the message box), e.g. `/do open Calculator and work out 12 times 34`, and a model that can see drives your PC: it looks at a screenshot, picks one action (click, type, a key or shortcut, scroll, drag, wait), and Prestige carries it out with Windows' own mouse and keyboard input, then looks again. While it works Prestige becomes a small panel in the corner, always on top and left out of the model's screenshots: it shows what the model sees with the spot it's about to click, the step and why, **Do it** / **Skip**, **Ask before each step** (on by default) and **Stop**. It won't type passwords, pay for anything or send messages; it stops and says what you need to do. Afterwards every step and the model's summary are in the chat. Brains: Nex-N2.5-mini from the catalog (the default once it's installed; it was trained for computer use) or Qwen3.8 27B; on an RTX 3060 + 2060, Nex takes ~10 s a step and Qwen3.8 27B ~33 s (its 2-card setup runs the vision projector on the CPU). Primary screen only |
| 🧩 | **Sprite sheets** | A character's **Make sprites…** button draws them full-body in many poses on a transparent background with [VNCCS](https://github.com/AHEKOT/ComfyUI_VNCCS) (MIT, Qwen-Image 2.1 with its Pose Studio LoRA), then puts the sprites on one sheet that opens in the viewer and sits in the gallery. Pick 4 poses or all of VNCCS's. Measured on an RTX 3060 12 GB with Turbo (6 steps): 4 poses in about 12 min, most of it the model's first step (later steps take 6–9 s). VNCCS runs in a ComfyUI of its own (`apps\ComfyUI-VNCCS`, port 8190) so its packages never touch the Workstation's; Prestige pauses the Workstation's ComfyUI while it works and opens VNCCS in a window of its own, filled in for you (its Pose Studio draws the poses in that page, so leave it open). The first click sets it up: ComfyUI, VNCCS, a Python 3.12 environment and its Qwen-Image 2.1 models, about 25 GB |
| 🎭 | **Characters** | Make personas to talk to (the picker beside the model menu): a name, a personality, a voice (any Kokoro voice, a VoxCPM2 voice cloned from a 5–30 s recording, or one designed from words, both right in the editor), a face, and their own memory. Pick one and chat, the Voice screen and Live calls talk as them (a Live call shows their face); *"remember that…"* goes into their memory, and your memory is theirs too unless you switch it off. Name them (or say "you") in an `/image` or `/video` prompt and their face is the reference picture, or pick them in Studio's **Reference image** slot. Chats remember who they were with |
| 📱 | **Phone access** | **Settings → Phone access** (off until you switch it on): open the address it shows on your phone's browser (or scan the QR code), enter the 6-digit pairing code once, and chat with Prestige from the sofa. It's a remote for the app on your PC, so models, characters, your files, Deep Research and `/image` all work, replies stream in as they're written, renders show inline, and Past chats are the same on both. Works over Wi-Fi, or from anywhere with [Tailscale](https://tailscale.com) on the PC and the phone. Only devices on your own network are answered, each phone keeps its own token (unpair any time), and five wrong codes lock pairing for five minutes. Add it to the home screen for an app-like icon |
| 🤖 | **Android app** | `Prestige-<version>.apk` from the release page, for Android 10 and newer (made for the Galaxy S23 Ultra). It opens the same phone page with the camera and microphone allowed, which a phone browser blocks on a home-network address: **Voice** (hands-free talk with the chat's model, replies spoken in the PC's voice, talk over it to interrupt), **Live** (the Live model sees your phone's camera, front or back), the composer's **mic** for dictation, and **photos** (take one or pick from the gallery) for vision, `/image` references and `/edit`. **Studio** makes images, videos and songs on the PC with the same models, settings and **Reference image** as the desktop (a photo from the phone or a character's face), with Write lyrics and the **render queue** (progress, stop, try again). **Renders** is the PC's gallery: open any render to edit, animate, use as a reference, upscale, make a 3D model, remove the background, cut out of a video, make it talk, reuse its prompt or seed, or delete it. **System** shows each card's load, VRAM, temperature and power, RAM, the services and every model with Load / Unload (asking first when one may not fit), and tapping the name at the top picks the **character** to talk to. The menu has the rest of the desktop's panels: **Knowledge** (your files, and add one from the phone), **Missions** (switch on or off, run now, open the result, add a template or a daily mission), **Tools** (the groups models may use, and Use my files in every chat), **Get more models** (download from the catalog, with progress) and **Memory**. Scan the QR code in Settings → Phone access to connect and pair in one go; renders save to Pictures, Movies, Music or Download/Prestige. Build it with `android/build.ps1` |
| ⚙️ | **Workstation settings** | **Settings → Workstation settings…** or the System screen: every Workstation setting in one sheet. **GPUs**: the mode (one card, split, pool), the big and small card, each service's card, Ollama's context, llama.cpp's --fit and tensor split, what ComfyUI puts on a second card, the quick ComfyUI for click to select, and cards to leave alone. **Services**: Ollama's keep-alive, KV cache and flash attention, when llama.cpp unloads and how many models it keeps, and whether ComfyUI and Open WebUI start. **Models**: each llama.cpp model's context, experts in RAM, GPU layers, KV cache and card, changed in place so the file's comments and your own edits stay. **Model file**: `llama-models.ini` itself. Save offers to restart just llama.cpp, or every service, so the change applies. Prestige also gets the Workstation ready and starts each service itself, with no PowerShell: the GPU plan, the config files and each service's command line come from Prestige, and the System screen's **Services** list has **start**, **stop**, **restart** and **log** on every row. Closing Prestige stops everything (never Prestige itself, even a build run from inside the Workstation folder) |
| 📦 | **Packs** | **System → Packs** (or Settings): every model pack (fast chat, vision, main, deep, voice, images, video, computer use, Nex, music, music XL, transcribe, picture to 3D, talking, select, upscale, and Open WebUI) with what's already on this PC, whether it fits your cards and RAM, and **Get** with progress, **Pause** and **Resume**, and **Remove** (files other packs share are kept). It finds models wherever they are, including Comfy Desktop's shared models folder. **Engines**: update llama.cpp to the newest build for your driver and go back to the one before, update ComfyUI (its own install; Comfy Desktop updates itself) and Ollama |
| 🧰 | **Setup** | Makes the Workstation from nothing, inside Prestige: on a PC without one it opens by itself (or **Settings → Set up or repair the Workstation…**). Pick the folder, how several graphics cards are shared, and the model packs (the ones that suit the PC are ticked), then **Install** shows each step as it goes: the tools (Git, uv, Node.js, FFmpeg, Ollama, eSpeak, through winget), the Workstation's files, llama.cpp for your driver, the Python environments, ComfyUI (Comfy Desktop's when it's there), the packs, and one start of everything to check it works. Anything already in place is skipped, so running it again repairs a Workstation |
| 🧰 | **Get more tools** | A one-click catalog in the Tools menu: **Home Assistant**, **GitHub**, **Spotify**, **Gmail**, **Google Calendar**, **Notion**, **Todoist**, **Brave Search**, **Obsidian**, **YouTube transcripts**, **Wikipedia** and **time zones**. Add one (with its key, and a one-time Google sign-in where needed) and it joins the workstation's tool server while it runs, as its own group in the Tools menu; remove it the same way. Keys stay on your PC, in the workstation's `data\mcpo-extra.json`, and anything that changes something (a light, an email, an event) asks you first. Needs the matching Workstation update (`update-tools.ps1`) |
| 🔧 | **Tools in chat** | Web search, page fetching, the Reddit / Hugging Face / GitHub scout, files, PowerShell and browser control from the workstation's tool server, switched per group. Anything that changes something asks first. Only Web search, Past chats and Your files go with every message; the other groups are listed in one line each, and the model loads one when it needs it (or straight away when your message clearly does), so a short question starts answering in about 2 s instead of 20 |
| 🌍 | **Explore a world** | Type `/world a fox walking through a misty forest` (or attach a picture to start from it) and Tencent's **Hy-Nomas** world model makes the first 5 seconds; `/world then the fox stops and sniffs the flowers` carries the same world on, and `/world then camera: W 2, W+Left 1.5` steers the camera with keys (W/A/S/D move, arrows turn, seconds each). The chat model writes each step in the structured form Hy-Nomas was trained on; every reply is the whole world so far as one video. On an RTX 3060 at 832×480 about 1 min 45 s per 5 s segment, up to 4 segments (each keeps ~2.5 GB of history in RAM). Needs the **Explore a world** pack (26.7 GB). Its decoder is under NVIDIA's non-commercial licence: research and evaluation only |
| 🖌️ | **Images in chat** | Type `/image a lighthouse at dusk` (or *"draw me…"*, *"make an image of…"*, or click the picture button) and Qwen-Image-2.1 (or its 4-step turbo) paints it right in the conversation, with live progress. Click the picture to open it; right-click for the full menu. `/video` (or *"make a video of…"*) makes an LTX-2.5 clip with sound the same way |
| 🎵 | **Songs in chat** | Type `/song a sea shanty about a cat who runs a bakery` (or *"write me a song about…"*) and the chat model writes it (a title, a style, the tempo, key and language, and lyrics with verses and choruses sized to the length in the song settings), then ACE-Step 1.5 sings it. Attach a picture (or right-click one → **Make a song about it**) and a model that can see writes the song about it. The song plays right in the chat with its lyrics under it; right-click for the rest. About 2½ min for a 2-minute song with Qwen3.6 35B writing it (40 s of writing, then the render) |
| 🎮 | **Canvas** | Ask for something you can see or play (*"make me a snake game"*, *"let's play chess"*, a chart, a 3D scene, or `/canvas` and anything) and the model writes it as one HTML page that opens in a panel beside the chat and runs there. **Code** shows (and lets you edit) what it wrote, **Rerun** starts it again, and when the page throws errors **Fix it** sends them back to the model for a corrected version. Pages run sandboxed on their own origin: they can load libraries from a CDN, but can't reach Prestige, your files or the local AI services |
| 🎨 | **Make it yours** | **Settings → Appearance**: a **Style** for how surfaces are built and what moves behind them (**Molded**, the default; **Classic**, the original flat look; and nine living styles: **Living Matrix**, **Cyberpunk**, **Earth & Nature**, **Energy**, **Frequency**, **Biological**, **Clockwork**, **Cosmic** and **Crystal**, each with its own panels, font, grow-in and a moving background that picks up while Prestige thinks or renders; Frequency's waves follow its voice), seven themes (Dragon red and gold by default, Sapphire, Emerald, Amethyst, Ember, Frost, Rose) or your own accent and trim colours, a **Glow and bloom** slider from Off to 150%, **Ember drift**: embers rise behind the app and flare up while Prestige talks. In Molded every panel, key and button swells out of one textured surface like the keys of a cast keybed, keys sink when pressed and light a gold LED when on, the text box and replies are carved in, and things grow into place (panels rise when a section opens, popovers and dialogs grow out of the button that opened them). Every theme works in every style; a living style comes with its own colours, and any theme or Accent/Trim recolours it. **Background animation** switches all the movement behind the panels off (it's also still when Windows asks for less motion), and **Background** puts your own picture or video (PNG, JPG, WebP, GIF, AVIF, MP4, WebM) behind everything, with Darken and Blur so text stays readable. Changes show as you make them |
| 😂 | **Emote reactions** | React to any reply with an emote (the smiley beside it), and Prestige reacts to your messages now and then too. It hears about your reaction in its next answer |
| 🎩 | **A mustache that talks** | Whenever Prestige speaks (Live calls, the Voice screen, a speaker button, Read replies aloud) the top hat's mustache moves with the real loudness of the voice |
| 🔊 | **Replies read aloud** | A speaker button on every reply, or switch on **Read replies aloud** in the message box and Kokoro reads each answer as it streams. The mic button talks to it |
| 🔎 | **Search past chats** | Search box in **Past chats** (Ctrl+K) finds every conversation containing your words, shows the passage and jumps to it. Models can search them too (*"what did we decide about…"*), via the **Past chats** tool |
| 🏷️ | **Know your models** | Every model shows what it can do (🔧 tools, 👁 vision, 🧠 thinking, 💻 code, 🔓 uncensored) and whether it fits in VRAM, detected automatically for anything you add |
| 🛒 | **Model catalog** | 29 models checked to run on a 12 GB card, with what each is good at, including Qwen3.8 27B Uncensored (the strongest reasoner here, ~30 tok/s fully on the GPU). One click downloads into the workstation and it's ready to pick |
| 🧠 | **Long-term memory** | What every model knows about you, kept by Prestige on this PC. Say *"remember that …"* in any chat, or open **Memory** (the line under the chat box) to add, find, edit or delete facts. Facts marked *always* go into every reply, the rest when they matter. With Open WebUI connected, its memory is copied in and the two stay in step, so Open WebUI can be switched off without losing anything |
| 📊 | **System dashboard** | Live GPU load, VRAM, temperature and power for every card, Load/Unload for every model, a what's-in-VRAM bar per card measured per program from Windows' own GPU counters (each model, ComfyUI, the voice server, the desktop, a browser or game by name), RAM and service status, and a warning before a model won't fit, using what that model actually took the last time it loaded and naming the other programs in the way |
| 🖼️ | **Studio** | A gallery of your real ComfyUI renders, with prompts read from the files, plus image generation (Qwen-Image-2.1, its turbo, or Z-Image-Turbo) and LTX-2.5 text-to-video with sound, with live progress. **Search** the prompts, file names and models; **star** a render (the star on its card, **S** in the viewer) and the **Starred** filter keeps your keepers; the **← →** keys (or the arrows on the picture) step through the gallery in the viewer. Ctrl-click or Shift-click cards to pick several, then star, copy or delete them together (Esc lets go). Drag a picture onto the create bar and choose **Reference image**, **Edit** or **Animate**. Big folders load 120 cards at a time as you scroll |
| 🎶 | **Music** | Studio's **Music** tab makes songs with ACE-Step 1.5 turbo through ComfyUI: describe the style (genre, mood, instruments, voice), write or paste lyrics with `[Verse]` / `[Chorus]` / `[Bridge]` tags (or click **Write lyrics for me** and the chat model writes them; leave it empty for an instrumental), and pick the length (30 s to 8 min), tempo, key, meter, lyrics language, quality and seed in **⚙ Settings**. **Quality → High** uses ACE-Step 1.5 XL (the Workstation's `music-xl` pack): a 4 min song in ~3 min with ~11 GB of VRAM, for the song editor too. Measured on an RTX 3060 12 GB: 30 s of music in 18 s, 2 min in 44 s, 4 min in 53 s, 8 min in 2 min 50 s, about 5.3 GB of VRAM up to 4 min and 5.8 GB at 8. Songs sit in the gallery (the **Songs** filter) with their lyrics, play in the viewer, and have the same right-click menu (reuse style and lyrics, reuse seed, copy lyrics, save a copy…). Needs the Workstation's `music` model pack |
| 🧍 | **Reference image** | Put a character or an item from your own picture into a new scene: pick, drop or paste it into Studio's **Reference image** slot, or drag a render there straight from the gallery and drop it on **Reference image** (or attach it in chat with the paperclip, paste or drop, or drag in a picture from the chat; hold a dragged render over **Chat** or **Studio** in the menu to switch screens), then `/image` or `/video` and describe the scene. Qwen-Image-2.1 keeps the subject's look (about 2 min at 1024²); for a video it makes that first frame at the clip's shape and LTX-2.5 animates it with sound (6–15 min for 4 s at 768×512: the low end when the models are still cached in RAM, the high end when both load from disk), or LTX animates your picture as it is. Mark it **Character** or **Item** for a closer match; these choices and the video's first frame are shared by Studio and chat (they show under the attached picture). Only use photos of real people with their permission |
| ✏️ | **Edit** | Change any image by instruction with Qwen-Image-2.1 ("make it night", "swap the car for a horse"): in Studio, or type `/edit make it night` in chat to edit the attached picture (or the last one made in that chat) |
| 🖌️ | **Paint to change** | Right-click a render (or **Paint to change…** in the viewer), paint over the part to change and say what should be there: only that area is redrawn by Qwen-Image-2.1 and pasted back through a soft-edged mask, so everything you didn't paint stays exactly as it was. Brush, eraser, undo (Ctrl+Z) and a size slider (`[` `]`); with nothing painted it edits the whole picture by instruction. About 1.5 min at 1280×1024 |
| 🖱️ | **Right-click menu** | On any render in the gallery, the viewer or a chat: open, show info, open in folder, edit, animate, use as reference image, reuse or copy the prompt, copy the image, file or path, save a copy, and delete (to the Recycle Bin) |
| 📋 | **Render queue** | Queue as many image and video jobs as you like (Studio's button says **Add to queue** while one renders, and chat's `/image` and `/video` wait their turn instead of failing). They run one at a time; each keeps the settings and seed it was added with. The queue under the create bar shows what's rendering (with progress), what's waiting and what's done; remove, stop, open or try again from there, and the Studio button shows how many are left. Windows tells you when one finishes while Prestige is in the background. The queue is kept on disk: if Prestige's window reloads (a full RAM can do that), the render that was going carries on and the waiting ones come back paused, with **resume** and **clear** |
| 🎬 | **Animate** | Turn any image into a video (5 seconds by default) with Wan 2.2, or switch the model chip to **Wan 2.2 SVI** for a longer video in up to four chained shots (one prompt per shot, split with `|`). Its Settings pick the size, shots, shot length and the high- and low-noise models, which stay on your PC. **Faster video** (on by default) runs Wan 2.2 with SageAttention on RTX 30-series and newer cards: a 4-shot long video took 25 min instead of 29.5 on an RTX 3060 |
| ✂️ | **Song editor** | Right-click a song → **Redo a part…**, **Extend…**, **Cover in a new style…** or **Stems…** (or **Edit song…** in the viewer), or **♫ Start from your own song…** under Music's lyrics for a recording of your own (a demo, a voice memo, a hummed tune). **Redo a part**: drag over a stretch of the waveform and it's made again while the rest stays exactly as it was; change its lines in the lyrics for new words, or leave them for a new take. **Extend**: click where it should carry on from (the end, or earlier to leave out an ending) and add 15 s to 4 min, sung from the lyrics you give for the new part. **Cover**: the same melody and structure in a new style, with the same or new lyrics, and how closely to follow the original; cover a recording of just singing and a band is built around it. **Stems**: tick the parts (vocals, an instrumental without them, drums, bass, guitar, keys, synth, strings, backing vocals, percussion, brass, woodwinds) and each comes out as a file of its own, made by ACE-Step's base model listening to the whole song (~35 s a part for a minute of music). The tempo, key, meter and language come from the song (set them for your own recordings), the new song lands in the gallery next to the original, and songs go up to 8 min. ACE-Step 1.5 turbo through the Workstation's `workstation_music` node, the way ACE-Step's own pipeline repaints (the part silenced and masked, the rest put back at every step) and covers (the original turned into its 5 Hz melody hints). Measured on an RTX 3060 12 GB: a 60 s song redone or covered in 20–26 s, extended to 90 s in 26–30 s |
| 🎛️ | **Generation settings** | Shape and size, quality (steps), how many images and seed for pictures; resolution, length, frame rate, quality and seed for video; length (up to 8 min), tempo, key, meter, language and seed for songs. Shared by Studio (**⚙ Settings**) and chat (the sliders button), with defaults that suit a 12 GB card, a time estimate, and a VRAM estimate per card (for LTX-2.5, measured: how much of the model stays on the card; every length up to 10 s fits a 12 GB card) with a warning before a pick is likely to run out of VRAM. Right-click a render to reuse its seed |
| 📞 | **Live calls** | A hands-free voice (and webcam) call: just talk. Whisper turbo hears you, Qwen3.5 answers (seeing the current camera frame when the camera is on) and the reply is spoken as it streams, about 2.5–3.5 s after you stop talking. Talk over it and it stops at once and listens. Mute, camera, voice picker (VoxCPM2 cloned voices included) and the whole call saved in **Past chats**. [How it fits a 12 GB card ↓](#-live-calls) |
| 🎙️ | **Voice conversation** | Push-to-talk or hands-free, with Whisper large-v3-turbo listening on the GPU and Kokoro speaking each sentence as the reply streams. Talk over it to interrupt |
| 🗣️ | **Expressive voices** | Pick a VoxCPM2 voice (Aria, Sterling, Nova, Atlas, Ember) **Clone a voice…** from a 5–30 second recording, or **Design a voice…** from words (*"a gravelly old pirate, slow and amused"*): VoxCPM2 makes 2–3 takes to listen to and you keep one, which is then reused like a cloned voice (on an RTX 3060: 3 takes in ~45 s, ~90 s when VoxCPM2 first loads, 6.2 GB of VRAM). It speaks once the reply is written, and the chat model steps aside on the GPU while it talks |
| 🎩 | **A living avatar** | The top-hat's red eye and gold rings pulse with its actual voice |
| 👀 | **Webcam vision** | *Ask about this* sends the frame to Gemma 4, live captions, and a camera button in chat |
| ⚡ | **One click** | Opening Prestige starts the AI stack; closing it shuts everything down and frees the GPU |

## 📞 Live calls

Click **Live** in the dock (or **Start a Live call** on the Voice screen). Prestige gets the GPU ready (about 5 s, or ~35 s
the first time VoxCPM2 loads), then listens. Talk, pause, and it answers; talk while it's speaking and it stops and listens.
A pause mid-sentence is fine: if you carry on before it says anything, your two halves are joined into one question.
**Esc** or **End** hangs up, and the call is in **Past chats** as *Live call · date*.

Everything stays on the GPU at once, so it fits the card instead of swapping. Measured on the RTX 3060 12 GB with
`nvidia-smi`, including the Windows desktop's ~0.5–1 GB:

| Voice | Loaded together | VRAM in use (whole card) | End of speech → first sound |
|---|---|---|---|
| VoxCPM2 (designed or cloned) | Whisper large-v3-turbo + VoxCPM2 + **Qwen3.5 2B** (16k context) | ~10.6 of 12 GB, ~1.4 GB free | ~2.5–3.5 s (median 3.2 s) |
| Kokoro | Whisper large-v3-turbo + **Qwen3.5 4B** (16k context); Kokoro runs on the CPU | ~5.8 of 12 GB | ~3–4.5 s (median 3.7 s) |

The times include the 0.65 s of silence that tells it you've finished. Each turn's time is shown at the top right of the
call (hover it for where the time went). The Live model is picked to leave ~1 GB free: the 4B doesn't fit beside VoxCPM2
(about 0.4 GB would be left, and when Windows runs short it moves GPU memory into system RAM, making speech many times
slower rather than failing), so VoxCPM2 voices get the 2B. Get both models from the catalog (Qwen3.5 2B and 4B); the
workstation's `voice` pack installs them. With a second GPU (the workstation's split mode), the Live model runs on the
small card and the voices on the big one, so the call picks the model that fits the small card instead.

VoxCPM2 runs at about 1.2× real time here, so it streams: each sentence starts playing once enough of it is made to finish
without a gap. Headphones work best; with speakers, echo cancellation keeps its own voice from interrupting it, and a
transcript that's just its own words is ignored.

**Quick mode.** The call's **Mode** picker switches to **Quick**: one small model, Liquid AI's **LFM3-Audio 2B**, hears you and answers aloud, with no Whisper, chat model or separate voice. Measured on the RTX 3060s: **0.9–1.3 s** from the end of your speech to the first sound (including the same 0.65 s wait; the model itself takes ~0.4 s), and ~2.4 GB of VRAM. It's quick but simple: one voice, English only, little reasoning, no camera, and Quick calls aren't saved to Past chats. It needs the **Quick talk** pack (1.4 GB) and llama.cpp **b11960 (v0.8.0)** or newer (Packs → Engines → Update). LFM3-Audio is under Liquid AI's LFM Open License v1.0, free to use for companies under $10M a year in revenue.

## 📸 Screenshots

Real screenshots on the reference PC (RTX 3060 12 GB + RTX 2060 6 GB), Molded style with the Dragon theme.

### New in 0.50.0: everything in one app

<table>
  <tr>
    <td width="50%"><img src="docs/shots/setup-where.jpg" alt="Setup: where and how"><br><p align="center"><b>Setup: where and how</b></p></td>
    <td width="50%"><img src="docs/shots/setup-packs.jpg" alt="Setup: pick the packs"><br><p align="center"><b>Setup: pick the packs</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/setup-run.jpg" alt="Setup, installing"><br><p align="center"><b>Setup, installing</b></p></td>
    <td><img src="docs/shots/packs.jpg" alt="Packs and Engines"><br><p align="center"><b>Packs and Engines</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/memory.jpg" alt="Memory"><br><p align="center"><b>Memory</b></p></td>
    <td><img src="docs/shots/memory-chat.jpg" alt="Remember that…"><br><p align="center"><b>"Remember that…"</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/services.jpg" alt="Services, started by Prestige"><br><p align="center"><b>Services, started by Prestige</b></p></td>
    <td><img src="docs/shots/workstation-settings.jpg" alt="Workstation settings"><br><p align="center"><b>Workstation settings</b></p></td>
  </tr>
</table>

### Everything else

<table>
  <tr>
    <td width="50%"><img src="docs/chat.jpg" alt="Chat with /image"><br><p align="center"><b>Chat with /image</b></p></td>
    <td width="50%"><img src="docs/shots/chat-streaming.jpg" alt="Streaming, with thinking"><br><p align="center"><b>Streaming, with thinking</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/studio.jpg" alt="Studio"><br><p align="center"><b>Studio</b></p></td>
    <td><img src="docs/shots/render-queue.jpg" alt="Render queue"><br><p align="center"><b>Render queue</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/research.jpg" alt="Deep Research report"><br><p align="center"><b>Deep Research report</b></p></td>
    <td><img src="docs/shots/research-working.jpg" alt="Deep Research, working"><br><p align="center"><b>Deep Research, working</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/storyboard.jpg" alt="Storyboard"><br><p align="center"><b>Storyboard</b></p></td>
    <td><img src="docs/shots/canvas.jpg" alt="Canvas"><br><p align="center"><b>Canvas</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/music.jpg" alt="Music"><br><p align="center"><b>Music</b></p></td>
    <td><img src="docs/shots/song-editor.jpg" alt="Song editor"><br><p align="center"><b>Song editor</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/click-to-select.jpg" alt="Click to select"><br><p align="center"><b>Click to select</b></p></td>
    <td><img src="docs/shots/select-result.jpg" alt="…and the result"><br><p align="center"><b>…and the result</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/paint-to-change.jpg" alt="Paint to change"><br><p align="center"><b>Paint to change</b></p></td>
    <td><img src="docs/shots/right-click-menu.jpg" alt="Right-click menu"><br><p align="center"><b>Right-click menu</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/laser.jpg" alt="Laser files"><br><p align="center"><b>Laser files</b></p></td>
    <td><img src="docs/shots/characters.jpg" alt="Characters"><br><p align="center"><b>Characters</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/system.jpg" alt="System, two GPUs"><br><p align="center"><b>System, two GPUs</b></p></td>
    <td><img src="docs/shots/system-models.jpg" alt="Models and what's in VRAM"><br><p align="center"><b>Models and what's in VRAM</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/voice.jpg" alt="Voice"><br><p align="center"><b>Voice</b></p></td>
    <td><img src="docs/shots/live.jpg" alt="Live call (camera off)"><br><p align="center"><b>Live call (camera off)</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/do-it-for-me.jpg" alt="Do it for me"><br><p align="center"><b>Do it for me</b></p></td>
    <td><img src="docs/shots/get-more-tools.jpg" alt="Get more tools"><br><p align="center"><b>Get more tools</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/knowledge.jpg" alt="Knowledge"><br><p align="center"><b>Knowledge</b></p></td>
    <td><img src="docs/shots/missions.jpg" alt="Missions"><br><p align="center"><b>Missions</b></p></td>
  </tr>
  <tr>
    <td><img src="docs/shots/model-catalog.jpg" alt="Model catalog"><br><p align="center"><b>Model catalog</b></p></td>
    <td><img src="docs/shots/styles-picker.jpg" alt="Settings → Appearance"><br><p align="center"><b>Settings → Appearance</b></p></td>
  </tr>
</table>

### 🎨 Eleven styles

The same chat in each living style (Settings → Appearance → Style).

<table>
  <tr>
    <td width="33%"><img src="docs/shots/style-cyberpunk.jpg" alt="Cyberpunk style"><br><p align="center"><b>Cyberpunk</b></p></td>
    <td width="33%"><img src="docs/shots/style-living-matrix.jpg" alt="Living Matrix style"><br><p align="center"><b>Living Matrix</b></p></td>
    <td width="33%"><img src="docs/shots/style-clockwork.jpg" alt="Clockwork style"><br><p align="center"><b>Clockwork</b></p></td>
  </tr>
  <tr>
    <td width="33%"><img src="docs/shots/style-cosmic.jpg" alt="Cosmic style"><br><p align="center"><b>Cosmic</b></p></td>
    <td width="33%"><img src="docs/shots/style-crystal.jpg" alt="Crystal style"><br><p align="center"><b>Crystal</b></p></td>
    <td width="33%"><img src="docs/shots/style-energy.jpg" alt="Energy style"><br><p align="center"><b>Energy</b></p></td>
  </tr>
  <tr>
    <td width="33%"><img src="docs/shots/style-frequency.jpg" alt="Frequency style"><br><p align="center"><b>Frequency</b></p></td>
    <td width="33%"><img src="docs/shots/style-biological.jpg" alt="Biological style"><br><p align="center"><b>Biological</b></p></td>
    <td width="33%"><img src="docs/shots/style-earth-nature.jpg" alt="Earth & Nature style"><br><p align="center"><b>Earth & Nature</b></p></td>
  </tr>
</table>

## 🖥️ Requirements

- **The AI stack (the Workstation)**, which ships inside Prestige ([`engine/`](engine)). On the first start **Setup**
  installs it with the model packs you pick, and **Packs** adds more later. Prestige talks to Ollama, llama.cpp, ComfyUI,
  Kokoro, the voice server and (optionally) Open WebUI on `127.0.0.1`, and starts and stops them itself. Whisper turbo and the VoxCPM2 voices come with the workstation's
  `voice` pack; without it, Prestige uses Open WebUI's Whisper and Kokoro.
- **An NVIDIA GPU.** Built and tested on an RTX 3060 12 GB with 32 GB of RAM, and on an RTX 3060 12 GB + RTX 2060 6 GB.
  With several cards Prestige shows meters for each, and checks every fit against the card the model will load on (the
  workstation decides which service runs where; see its
  [GPU guide](engine/docs/GPUS.md)). Smaller cards work too:
  fit chips, context sizes and Studio's warnings follow the VRAM that's there, less what other programs hold on the card.
- **Windows 11** (WebView2 is built in). Linux and macOS are the next goal.

## 🚀 Install

Grab **`Prestige_<version>_x64-setup.exe`** from the [Releases](https://github.com/Mr5elfDe5truct/prestige/releases/latest)
page and run it. It installs to `C:\Program Files\RG Studios\Prestige` (Windows asks for admin approval once) and adds
Prestige to the Start Menu and the desktop.

On the first start, **Setup** opens by itself: pick a folder (default `%USERPROFILE%\RG Studios\Workstation`) and the
model packs (the ones that suit your PC are ticked), and it installs the AI engines, the models and everything they need,
showing each step as it goes. Add or remove packs any time in **System → Packs**. Already have a Workstation? Prestige
finds it and keeps its files in step with each release (your own `llama-models.ini` is never overwritten).

### 🛠️ Build from source

You need [Node.js](https://nodejs.org) LTS, [Rust](https://rustup.rs) (stable, MSVC) and
[Visual Studio 2022 Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) with **Desktop development with C++**.

```powershell
git clone https://github.com/Mr5elfDe5truct/prestige
cd prestige
npm install
npm run tauri dev     # development window with hot reload
npm run tauri build   # installer in src-tauri\target\release\bundle\nsis\
npm run check         # TypeScript check
npm test              # unit tests
```

Every pull request runs the same checks on GitHub: the TypeScript check, unit tests, the web build and `cargo clippy`.

## ⚙️ First run

On first launch Prestige asks **what to call you** (and, optionally, a few things about you every model should know). It uses them
in the greeting and tells every model who it's talking to. Change them any time in **Settings**.

Open **Settings** (the gear, top right):

1. **Workstation folder**: where the AI engines and models live (Setup fills this in). The default is
   `%USERPROFILE%\RG Studios\Workstation`. **Set up or repair the Workstation…** runs Setup again.
2. Optional: **Open WebUI API key**. Prestige keeps its own memory (**Memory…** in Settings, or click the memory line under the chat box); with Open WebUI connected, its memory is copied in and the two stay in step. Open WebUI also gives speech-to-text when the voice pack isn't installed:
   1. In Open WebUI (http://localhost:8080) open **Admin Panel → Settings → General** and turn on **Enable API Keys**.
   2. Open **Settings → Account → API keys → Create new secret key** and copy it.
   3. Paste it into Prestige, then click **Test** and **Save**. It's stored only on your PC, in `%APPDATA%\com.rgstudios.prestige`.
3. Optional: **Keep the AI services running when Prestige closes**.
4. Optional: **Workstation settings…** (also on the System screen) changes how the Workstation runs without opening a
   file: which GPU each service uses, Ollama's context, keep-alive and KV cache, each llama.cpp model's context,
   experts in RAM and cache, whether ComfyUI and Open WebUI start, and the whole `llama-models.ini` if you want it.
   Save, then **Restart services now**.

Mic or camera blocked? Check **Windows Settings → Privacy & security → Microphone / Camera → let desktop apps access**.

## 🏗️ How it's built

| Part | What |
|---|---|
| `src/` (TypeScript + Vite) | `main.ts` chat (and images, songs, read-aloud and search in it) · `chatrender.ts` + `chatknowledge.ts` + `chathistory.ts` + `chattools.ts` chat's bubbles, sources, saved chats and tool steps · `chatmedia.ts` + `chatstories.ts` + `chatagents.ts` what chat makes and runs (pictures, songs, drama, Director, Research, Computer use) · `phoneaccess.ts` + `launch.ts` phone access and the launch screen · `songwriter.ts` lyrics for songs · `songedit.ts` the song editor · `knowledge.ts` chat with your files · `research.ts` Deep Research · `missions.ts` Missions · `transcribe.ts` Transcribe · `computer.ts` Do it for me · `characters.ts` Characters · `talking.ts` Make it talk · `sprites.ts` Make sprites · `director.ts` Director · `inpaint.ts` Paint to change and click to select · `phone.ts` Phone access settings · `toolstore.ts` the tool store · `theme.ts` + `embers.ts` + `mesa.ts` + `skins/` Appearance and styles · `emotes.ts` reactions · `talk.ts` the talking mustache · `canvas.ts` the Canvas · `model3d.ts` the 3D viewer · `system.ts` dashboard · `studio.ts` gallery and generation, with `modes.ts` (what each mode renders with, and how long), `cards.ts` + `gallery.ts` the gallery and lightbox, `renderactions.ts` + `rendermenu.ts` + `fileactions.ts` what you can do to a render, `swap.ts` Swap a character, `refslot.ts` + `settingsform.ts` + `clickselect.ts` the create bar, `renderapi.ts` + `studiophone.ts` renders for chat, Film and phones, `queuestore.ts` the render queue on disk · `reference.ts` reference images · `voice.ts` + `speech.ts` voice · `live.ts` + `livespeech.ts` + `mic-worklet.js` Live calls · `camera.ts` webcam · `tools.ts` chat tools · `memory.ts` + `memorypanel.ts` memory and the Memory sheet · `packs.ts` Packs and Engines · `setup.ts` Setup · `backends.ts` Ollama / llama.cpp |
| `src-tauri/` (Rust + Tauri 2) | Knowledge's file reading (PDF pages, .docx, text), passages, embeddings and vector search (`knowledge.rs`), the Canvas's own origin (`canvas.rs`), a small JSON store (characters), the phone server and its page (`phone.rs`, `phone/index.html`), the tool store's added servers and sign-ins (`toolstore.rs`), running the Workstation's transcriber (`transcribe.rs`), setting up and running VNCCS for sprite sheets (`sprites.rs`), joining a Director's shots, song and subtitles with ffmpeg (`director.rs`), screenshots, mouse and keyboard for Do it for me (`computer.rs`), GPU (every card) and RAM readouts, the workstation's GPU plan, chat files, chat search and settings, the Workstation's settings files (`workstation.rs`), starting, stopping and restarting each service and reading its log (`services.rs`), getting the Workstation ready to start: GPU plan, config files and each service's command line (`prep.rs`), model packs and engine updates (`packs.rs`), Setup (`setup.rs`), keeping the Workstation's files in step with the ones Prestige ships (`engine.rs`), gallery thumbnails, ComfyUI websocket and uploads, mic and camera permissions |
| `engine/` (PowerShell, Python) | The Workstation's own files, shipped inside every release: the tool server's config and the Reddit / Hugging Face / GitHub scout, the voice server (Whisper + VoxCPM2) and transcriber, ComfyUI workflows and nodes, the Open WebUI theme, and the scripted installer (`engine/install.ps1`) |
| `android/` (Java, no Gradle) | The Android app: `MainActivity.java` the WebView, permissions, file picking and saving · `Relay.java` the local relay to the PC · `SetupServer.java` + `assets/setup.html` connecting and QR scanning (jsQR, Apache-2.0) · `build.ps1` builds and signs the APK |
| Look | Dragon red & gold · fonts Rye, Oxanium, IBM Plex Sans and JetBrains Mono, bundled from Fontsource (SIL OFL) |

## 🔗 The Workstation inside

Prestige and the **Custom AI Workstation** are one product now: [`engine/`](engine) holds the services' scripts, Python
servers, ComfyUI workflows and theme, and every Prestige release ships them. The old custom-ai-workstation repo is archived.

For code there's **[Prestige IDE](https://github.com/Mr5elfDe5truct/prestige-ide)**, an agent that builds, fixes and explains
code in your projects on the same models. The code button in the top bar opens it (or its download page), and closing
Prestige leaves the AI stack running while Prestige IDE is open.

## 💖 Support

Prestige is free and always will be. If it saves you a subscription, you can help keep it going on
[GitHub Sponsors](https://github.com/sponsors/Mr5elfDe5truct). Every sponsor helps fund new features, more models and
Linux and macOS support.

## 🙏 Credits

**Designed and built by Ryan B. Gyles · R.G. Studios.**

Built on [Tauri](https://tauri.app) (PDF text by [pdf-extract](https://github.com/jrmuizel/pdf-extract)), and powered by [Ollama](https://ollama.com), [llama.cpp](https://github.com/ggml-org/llama.cpp),
[Open WebUI](https://github.com/open-webui/open-webui), [ComfyUI](https://github.com/comfyanonymous/ComfyUI),
[Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI), [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
and [VoxCPM](https://github.com/OpenBMB/VoxCPM).
Models by Qwen (including Qwen3.5 2B and 4B for Live calls and Qwen3-Embedding for Knowledge), Google (Gemma), Meta (Llama), Lightricks (LTX), Wan-AI, MeiGen (InfiniteTalk), Meta (SAM 3.1), ZhengPeng7 (BiRefNet), ByteDance (SeedVR2), ACE Studio and StepFun (ACE-Step), Nex-AGI (Nex-N2.5), FermionResearch (Phonon-2), NVIDIA (Nemotron 3 Diarization), TencentARC (Pixal3D), Tongyi (Z-Image), OpenAI (Whisper) and OpenBMB (VoxCPM2).

## 📜 License

[MIT](LICENSE) © 2026 Ryan B. Gyles. The apps and models it connects to keep their own licenses.
