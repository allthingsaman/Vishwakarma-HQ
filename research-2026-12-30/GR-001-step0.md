# GR-001: Step 0, research again (30 Dec 2026)

## Summary
1. The two picture models in use (Z-Image-Turbo, FLUX.2 klein 4B) are still the best safe choice for a 4 GB card.
2. Worth trying in phase 2: a free head-swap add-on for klein, FLUX.3 Image Klein, and a pose guide for Z-Image.
3. Cut-outs: a new BiRefNet-V2 is out, but it has no "general" weights yet. Test the older portrait weights for his face.
4. YouTube: dynamic thumbnails can now carry paired titles. Age-restricted videos get no test at all.
5. Phase 4 rules need softening before they are written: new data disagrees on "30-50 characters" and "face in every gaming thumbnail".

Marks: **[read]** = I opened the page or file. **[search]** = search summary only. **[my view]** = my judgement.
Nothing was run or tested on the laptop. No new model has been tried on the 4 GB card.

## Where the task stands
- Built: recipes and `build`, checks, blind critic, official stills, cut-outs, sharpening, `scene`, `blend`, `headset`, trends. [read: CHANGELOG, code]
- To build: phase 1 (face bank), rest of phase 3 (thumbnail card, designers' posts, ideas by itself), phase 4 (titles, description), phase 5 (learning). [read: task.md]
- From phase 2, not in the code: the "is it still him" face match, and the spare internet picture maker. I found neither in `gravity/`. [read: code search]
- Gravity's `CLAUDE.md` still says 0.1.0. The CHANGELOG says 0.2.0 and later. [read]

## Keep as planned

| Piece | Proof |
|---|---|
| stable-diffusion.cpp (MIT) | Very active. Latest build `master-1352` of 27 Dec, with a Windows CUDA 12 zip. [read: [release data](https://api.github.com/repos/leejet/stable-diffusion.cpp/releases/latest)] |
| FLUX.2 klein 4B (Apache 2.0) | Model card: Apache 2.0, commercial use allowed, multi-reference editing. [read: [card](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)] |
| Z-Image-Turbo (Apache 2.0) | Card says Apache 2.0. Z-Image-Edit is still "to be released". [read: [card](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo), [repo](https://github.com/Tongyi-MAI/Z-Image)] |
| Real pictures first, his head set in by code | No free method found that is proven better at keeping his face. [my view] |
| BiRefNet general for cut-outs (MIT) | The V2 general weights are "not available yet". [read: [V2 repo](https://github.com/ZhengPeng7/BiRefNet-V2)] |
| Real-ESRGAN for sharpening | No clearly better small replacement confirmed. [my view] |
| Words drawn by code, free fonts | No reason to let a picture model draw words. [my view] |
| Claude as ideas writer, title writer and blind critic | It costs nothing extra and no click-score model can be trusted. [my view] |
| Face finder YuNet | In use, small, works. [read: code]. I did not search for a newer one. |
| Test & compare: 3 thumbnails or titles, winner by watch time, desktop only | Help page agrees with the spec. [read: [help](https://support.google.com/youtube/answer/16391400?hl=en)] |
| AI-made thumbnails need no "altered content" label | Help page lists "using generative AI tools to create or improve a ... thumbnail" as not needing disclosure. [read: [help](https://support.google.com/youtube/answer/14328491?hl=en)] |

## Better option found (or worth a test)

### 1. Head-swap add-on (LoRA) for klein 4B
- **What:** "BFS Best Face Swap", file `bfs_head_v1_flux-klein_4b.safetensors`. [read: [card](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap)]
- **Why:** It answers the spec's open question "face swap or head setting?". It runs on the model he already has.
- **Licence:** MIT on the card. The base model is Apache 2.0. [read]
- **Date, size:** not shown on the page.
- **Memory:** klein plus a small add-on, so about what klein needs now. [my view]
- **Care:** The card says no public figures and no people without consent. Use it for **his own face only**. That matches the task. [read]
- **Not proven:** that stable-diffusion.cpp loads this file correctly. The input order is unusual. [search]
- **Spec change:** phase 2, try it beside head setting on three scenes. Keep the better one.

### 2. FLUX.3 Image Klein (a new, bigger klein)
- **What:** 5.6 billion weights, makes and edits pictures, takes up to 10 reference pictures. [read: [guide](https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/models/flux3.md), [VentureBeat](https://venturebeat.com/technology/black-forest-labs-opens-flux-3-image-klein-weights-with-free-commercial-use-limited-to-smaller-businesses)]
- **Date:** 15-16 Oct 2026. The 23 Dec research missed it. [read]
- **Files:** Q2_K 2.28 GB, Q3_K 2.81 GB, Q4 3.51 GB [read: [files](https://huggingface.co/leejet/flux-3-image-klein-GGUF/tree/main)]. It also needs Qwen3-VL 4B, 2.5 GB at Q4 [read: [files](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF/tree/main)]. About 5.3 GB of new download, if the FLUX.2 VAE he has is reused (the guide allows it).
- **Memory:** The maker says 8 GB minimum [read: VentureBeat]. With Q3 and `--offload-to-cpu` it may fit in 4 GB. **Untested.** [my view]
- **Speed:** 16 steps against 4 today, so expect several times slower. [my view]
- **Licence:** FLUX Kommunity License, **not Apache**. Commercial use of pictures is free under US$5 million yearly revenue. You must filter or review outputs, and mark AI use where law asks. [read: [licence](https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md)]
- **Spec change:** an optional third model, only if it clearly beats klein 4B on the same three scenes. klein 4B stays the default, mainly because Gravity may be open-sourced. [my view]

### 3. Pose guide for Z-Image (for the pose pack)
- **What:** Z-Image-Turbo ControlNet Union 2.1 "lite". It makes the scene follow a pose or depth picture. [read: [card](https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1)]
- **Why:** The scene can get the body pose and head direction that his photo needs. Head direction was a failure on 23 Dec.
- **Date:** lite added 12 Jan 2026. [read] **Licence:** Apache 2.0. [read] **File:** 2.02 GB. [read: [files](https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1/tree/main)]
- **Memory:** extra 2 GB, moved in and out of the card. Untested. [my view]
- **Needs:** a program build with the 27 Dec fix for lite ControlNet (`master-1349` or later). The spec's build is `master-1288`. [read: [releases](https://github.com/leejet/stable-diffusion.cpp/releases)]
- **Spec change:** optional input in `scene`. Try it only if scenes keep coming out in the wrong pose.

### 4. Better cut-out weights for his face
- **What:** BiRefNet has portrait and matting weights, besides "general". All MIT, with ONNX files. [read: [repo](https://github.com/ZhengPeng7/BiRefNet)]
- **Why:** The face bank is all portraits. Hair edges may come out better. [my view]
- **Memory:** about 3.5 GB of card memory at FP16 [read]. The spec saw DirectML run out, so the processor stays the safe road. [read: spec]
- **Spec change:** phase 1, compare "general" and "portrait/matting" on 3 of his photos.
- **BiRefNet-V2** (weights 4 Dec 2026): lite ONNX is only 72 MB at FP16, with 2.0 GB peak [read: [repo](https://github.com/ZhengPeng7/BiRefNet-V2)]. But it is trained only on benchmark sets. MIT plus the DINOv3 licence (commercial use allowed, with limits). Watch for its general weights.

### 5. YouTube facts to add (phases 4 and 5)
- **Dynamic thumbnails:** 2 or 3 thumbnails, **each with an optional paired title**. Runs until stopped. Aims at watch time. Cannot run together with Test & compare. Needs 24 hours or 30,000 impressions for a reliable result. Not for Shorts, Made for Kids or age-restricted videos. [read: [help](https://support.google.com/youtube/answer/18997321?hl=en)]
  - **Spec change:** phase 4 should write three thumbnail-and-title **pairs** (it already does). Phase 5's `--won` should also accept "ran dynamic, no single winner".
- **Gore:** the policy says shocking violent or gory thumbnails are prohibited. Borderline ones may be age-restricted or removed. [read: [policy](https://support.google.com/youtube/answer/9229980?hl=en)] Age-restricted videos cannot be tested. [read: test help page]
  - **Spec change:** make the blood warning stronger: "you may lose the A/B test". It stays a warning.

### 6. Phase 4 rules: soften two before writing them
- **Title length.** The spec says 30-50 characters. A study of 7.9 million long videos (27 Sep 2026) found titles under 40 characters did worse, and gaming did best at 80+. [read: [TubeAI](https://tubeai.app/blog/youtube-titles/youtube-title-length)] It is a tool maker's study, not split by language, and movies are not covered.
  - **Suggestion [my view]:** keep "film or game first". Refuse only over 100. Do not warn on length alone. Let the three titles differ in length, so his own test decides.
- **Face in gaming.** Spec step 16 says "his face in every one". A study of 10,280 thumbnails (updated 27 Dec 2026) found faces on 59.7% of both big hits and usual videos. Only 21% of gaming thumbnails in it show a face. [read: [1of10](https://1of10.com/research/youtube-thumbnails)] English channels only.
  - **Suggestion [my view]:** make it a default, not a rule. This changes what he gets, so **ask him first**.

## Looked at and not worth it

| Model or method | Why not |
|---|---|
| Qwen-Image-2.1 | Research-only licence. [search] |
| Ideogram 4.6 Dev (9 Dec 2026) | 9.3 billion weights, own limited licence, builds aimed at 24 GB cards. [search] |
| Mage-Flow (Microsoft, 4 billion, 22 Jul 2026) | MIT, but the page says "research purposes only and are not intended for product or service deployment". [read: [repo](https://github.com/microsoft/Mage)] |
| MOSS-Image (Oct 2026) | Needs a 9 billion text reader plus a LoRA for editing. Too heavy here. [read: guide; "too heavy" is my view] |
| PuLID (face identity) | In this program it works only with FLUX.1, through a script mode, and its face step uses insightface. [read: [guide](https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/models/pulid.md)] |
| inswapper (common face swap) | Model is for non-commercial research only. [search] |
| Gemini picture API | No free tier for any picture model on the price page. [read: [pricing](https://aistudio.google.com/docs/pricing), first 100,000 characters] |

**The spare internet picture maker:** Cloudflare Workers AI still gives 10,000 free "neurons" a day. FLUX.2 klein 4B costs about 104 per megapixel, so roughly 90 pictures a day without input pictures. [read: [pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/)] It is not in the code yet.

## Could not check
- Whether any new model or add-on really fits and runs on his 4 GB card. Nothing was run.
- Which program build and which model files are on his D drive today (Windows side).
- The size and date of the head-swap add-on.
- SeedVR2 as a sharper upscaler: the program supports it [read], but I did not read its size, memory or licence.
- A free expression-naming model for unnamed photos. Not searched. Claude can name them by looking. [my view]
- SFace match threshold: the model page gives none. [read] OpenCV's usual example value is 0.363 for cosine [my view, from memory]. Set it from his own photos.
- Whether Cloudflare's free tier still needs no card.
- How India's IT rules of 20 Feb 2026 on AI-made content apply to a creator's thumbnail. They put duties on platforms and user declarations; nothing I found names thumbnails. [search]
- Title and thumbnail data for Hindi or Hinglish channels. None found.
- The designers' new posts: not fetched (not part of this job).

## The spec's Step 0 questions

| Question | Answer |
|---|---|
| Anything newer in picture models? | **Answered.** Yes: FLUX.3 Klein and others. None safely replaces the two in use. See above. |
| What does the owner's plan give? | **Open.** I did not check his Google plan. The free API has no picture making. |
| YouTube's test and dynamic thumbnails? | **Answered.** See point 5. |
| The studies? | **Answered in part.** Two new ones change phase 4. None covers India. |
| Do versions, limits, prices still hold? | **Partly.** Web facts hold. The installed versions on Windows were not checked. |
| Code as it is today? | **Answered.** See "Where the task stands". |
| "Research last checked" date | **Not done.** I was told not to edit the spec. The builder should set it to 30 Dec 2026 or later. |
| How good is the set-in head with a posed face? | **Open.** Needs his face-bank clip. |
| Face swap or head setting? | **Open.** Test candidate found: the klein 4B head-swap add-on. |
| How do real stills of actors take the same setting? | **Open.** Needs a test on the laptop. |
| Is a less compressed model file worth the time? | **Open.** klein 4B Q8 is 4.3 GB against 2.46 GB for Q4 [read: [files](https://huggingface.co/leejet/FLUX.2-klein-4B-GGUF/tree/main)]. Time one scene with each. |
| SFace licence? | **Answered.** Apache 2.0. [read: [zoo](https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface)] Threshold open. |

## Suggested order for the next window [my view]
1. Phase 1 as planned, with the portrait cut-out comparison.
2. One small bake-off on three scenes: head setting against the head-swap add-on.
3. FLUX.3 Klein and the pose guide only if those scenes are still weak. Ask before any download.
4. Before phase 4, ask him about the two softer rules.
