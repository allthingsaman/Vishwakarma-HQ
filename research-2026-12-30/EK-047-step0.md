# EK-047 Step 0: research again (30 Dec 2026)

Marks used:
- **[read]** = I opened the page or file and read it. Web pages were read through a fetch tool or downloaded.
- **[search]** = from a search summary only. Do not trust it without checking.
- **[my view]** = my own judgement. Not tested.

No model was downloaded or run. No sound was heard. All quality points are still unproven.

## Short answer
- Keep the plan. Maya 2 Native stays as the first voice. [my view]
- Before building the voice part, run a small blind test with one recording: Maya 2 against ZONOS3-Mini, Chatterbox Hindi and Indic-Mio. [my view]
- Website pictures: the graphics engine EditKaro already has (HyperFrames 0.10.41) has a `capture` command. Try it before writing new capture code.
- The laptop's card has **4 GB**, not 6-8 GB (RTX 3050 Laptop, checked with `nvidia-smi`). [read]

## (a) Keep as planned
- **Maya 2 Native, release 1.0 of 25 Oct 2026, Apache-2.0.** Its card lists no newer checkpoint. [read] https://huggingface.co/maya-research/maya2-native
- **Languages:** 11 Indian languages and English. English words inside Indic sentences "vary by voice". [read, same card]
- **Size:** about 5 GB of weights. The maker states Linux, about 9.2 GB peak and a 12 GB card. [read]
- **Mimi part is CC-BY-4.0** and needs credit. [read]
- **Copying a voice:** 3-10 seconds, clean, one person, exact words, with permission. [read]
- **Feeling tags** are "best effort". So one reference clip per feeling is still right. [read; last part my view]
- **Jahnavi:** listed as "Adult female voice, warm, friendly", with Hindi and English. The 20 voices are "synthetic voice personas". The card also says they use synthetic and licensed voice data. It says nothing special about adverts. [read]
- **Tell listeners:** the card says to disclose synthetic speech, "especially in calls and media". It adds no audio watermark. The planned description line is right. [read]
- **HyperFrames for graphics:** Apache-2.0. [read] https://github.com/heygen-com/hyperframes
- **`editkaro/voice.py` is a voice cleaner**, so the new file needs another name. [read, file list and docs]
- **`capture.py` is built around a quoted line.** It also has `--plain` (page and headline). It refuses pages that need a login or a cookie yes. [read, file header]
- **Claude writes the script, existing EditKaro does the edit and stock clips.** I saw nothing that calls for a change. I did not search this much. [my view]

## (b) Better or extra options found

### 1. HyperFrames `capture` (best find for the website part)
- **What:** `capture` takes a website URL and saves it "as editable HyperFrames components". It is inside version 0.10.41, the one EditKaro pins. [read, npm package]
- It has flags `--skip-vision` (no AI captions) and `--skip-assets`. It also has a public-address rule. [read, strings in the package]
- The maker says it uses the real site's screenshots, colours, fonts and words. [read] https://hyperframes.heygen.com/guides/website-to-video
- **Why better:** spec step 10 (words, colours, logo, pictures) may be mostly ready, at no cost. [my view]
- **Licence / date:** Apache-2.0. Pinned 0.10.41 is dated 13 Dec 2026. Latest is 0.10.82, 30 Dec 2026. [read, npm]
- **Change in spec:** step 10 and 15: try `capture` first; write own code only for what is missing. Check how it treats login and cookie pages; EditKaro's rule must still hold. I did not run it.

### 2. Voice models to test beside Maya 2
None is proven better. These are candidates.

| Model | Why try it | Date | Licence | Weights | Doubts |
|---|---|---|---|---|---|
| [ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini) | 43 languages with Hindi. Copies a voice with no transcript. Emotion can be steered. Newer than Maya 2 | 12 Nov 2026 | Apache-2.0 | main file 1.8 GB; codec and other parts extra (about 9 GB download for the CUDA server) | 4 GB use not published. Server docs are for Linux. Nothing said on Hinglish |
| [Chatterbox Multilingual V3, Hindi](https://huggingface.co/ResembleAI/Chatterbox-Multilingual-hi) | A Hindi-only finetune. Has a strength control for emotion | 10 Jun 2026 (repo update) | MIT | about 3.2 GB | Tight on 4 GB [my view]. Hindi+English mix not stated. Adds a hidden watermark [search] |
| [Indic-Mio](https://huggingface.co/SPRINGLab/Indic-Mio) | Small. Card says it works well for mixed-language lines. Tags: happy, sad, angry, fear, surprise, disgust | 26 May 2026 | Apache-2.0 (codec MIT) | 1.2 GB | Copies voice from a speaker "embedding"; likeness may be weaker [my view] |

All cells are [read] unless marked.
- ZONOS3 details: [read] model card, https://github.com/Zyphra/ZONOS3-Mini and https://huggingface.co/blog/Zyphra/zonos3-mini . One review saw about 25 GB in use on a 48 GB card with a server setup [search]. That says little about the smallest setup.
- **Change in spec:** Step 0.1 gets these three names. Phase 1 adds one blind test by the owner's ear before `say.py` is fixed to one model. The plan stays model-neutral.
- Order to try [my view]: Indic-Mio (smallest), ZONOS3-Mini, Chatterbox Hindi.

### 3. Recording a live click or scroll
- Puppeteer's `page.screencast()` is now marked obsolete. Use `page.record()`. It needs a very new Chrome (153+) and, per the screencast page, FFmpeg. [read] https://pptr.dev/api/puppeteer.page.screencast (I did not open the `record()` page.)
- **Change in spec:** step 15: prefer screenshots animated in HyperFrames (same result each run) [my view]. Use live recording only where a real click must be seen.

### 4. nakkash (extra lead): does not beat the plan
- **What:** motion graphics from a JSON file, in Rust, no browser. Skill `nakkash-launch` makes a 15-25 second launch film from a project or website. [read] https://github.com/lefinehq/nakkash
- **Licence / date:** Apache-2.0 or MIT. Created 13 Nov 2026, v1.2.0 on 26 Dec 2026. [read]
- **Windows:** no. "Windows binaries are planned and not built or tested yet." Ready binaries are macOS Apple Silicon and Linux x86_64 only. Else build with Rust 1.92+ and a C compiler. [read] docs/guide/install.md
- **Hindi text:** docs say "full shaping for any script", and it ships the HarfBuzz port. The built-in font is Inter, which has no Devanagari, so a Hindi font must be given. Not tested. [read; font point my view]
- **Website picture:** nakkash does not draw web pages. The agent opens a headless browser and takes screenshots, then nakkash animates them. [read, SKILL.md]
- **Why not:** no Windows, a second graphics engine beside HyperFrames, and no voice. [my view]
- **Worth borrowing as ideas** (MIT): its questions when reading a site; "at least half of the film is the product doing its job"; a poster and a ready caption; replacing private data on screen with stand-ins. [read] These fit steps 10, 12 and 16. The last one is worth adding.

### Looked at and not advised
- **svara-TTS voice-copy beta** (named in the spec): Apache-2.0, about 10 s of voice, Hindi and Indian English, tags laugh/yawn/angry. But it is old: uploaded 23 Nov 2025, last change 3 Dec 2025. Weights about 6.6 GB, memory need not published. [read] Its base is from the Llama 3.2 family, so check that licence too [my view]. Low priority. https://huggingface.co/kenpath/svara-tts-voiceclone-beta
- **IndicF5:** MIT, 1.4 GB, needs a Hugging Face login to accept terms. Card does not mention English or mixed text. Fallback only. [read] https://huggingface.co/ai4bharat/IndicF5
- **rumik-oss 1:** good Hindi features, but non-commercial (CC-BY-NC). No. [read]
- **VoxCPM2:** Apache-2.0, Hindi, but about 8 GB (smaller GGUF builds exist). [read] https://github.com/OpenBMB/VoxCPM
- **OmniVoice:** weights non-commercial. [search]
- **MOSS-TTS v1.5:** Apache-2.0, Hindi [read]. Memory need on 4 GB not checked.
- **Pokka:** Apache-2.0, small (about 0.5 GB), lists `hi`, copies voices. Says English and big languages sound best. A spare choice. [read] https://huggingface.co/bgub/pokka

## (c) Could not check
- **The voice tool on D:** (`D:\EditKaro\tools\voice`, `maya-src`, `maya-m`). This session runs on Linux and the Windows disk is not opened. So "runs on 4 GB in 8 bits, about 6 seconds a try" is not re-checked.
- **Memory use on 4 GB** for every new model. No maker publishes it in what I read.
- **How any model sounds** in Hinglish, or how close the copy is. Only a listening test can say.
- **Windows support** of ZONOS3-Mini, Chatterbox and Indic-Mio.
- **Maya's code repo** on GitHub: the address I tried gave "not found". No 4-bit or GGUF build for 4 GB turned up. [search]
- **Google's consent-sentence page** linked in the spec: the link redirects; I did not follow it.
- **Advert structure guides** and YouTube's rule on made voices: not re-checked.
- **HyperFrames `capture` on Windows**, and what files it writes: not run.

## (d) The spec's Step 0 questions
1. **A newer or better voice model for Hindi and Hinglish, usable for adverts, on 4 GB?**
   **Partly open.** Newer and free: ZONOS3-Mini (Nov 2026). Smaller and free: Indic-Mio. None has a proven 4 GB figure or proven better Hinglish. A listening test decides. svara beta is not newer than Maya 2.
2. **Do the facts still hold (licences, sizes, code)?**
   **Mostly yes** for Maya 2: licence, size, languages, needs, voices, terms. **Open:** the 4 GB loading and the D: tool. In the repo, `capture.py`, `voice.py` and HyperFrames are as the spec says.
3. **Better way found?**
   **Yes, two small ones:** use HyperFrames `capture` for reading the website; add a voice bake-off. Both change only *how*. The builder should write them under "Changes while building".
4. **Date in "Research last checked"?**
   **Open.** I did not edit the spec. The builder can put 30 Dec 2026.

## One more note for the builder
The spec says the model "runs on Windows with 4 GB". The maker's own target is Linux. This laptop has both (dual boot, per HANDOVER.md). If Windows gives trouble, Linux is a second route for a test [my view]. EditKaro itself must still work on Windows.
