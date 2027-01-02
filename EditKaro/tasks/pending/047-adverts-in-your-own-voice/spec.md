# Spec EK-047: An advert for your website, app or product, in your own voice

- **Written:** 28 Dec 2026
- **Research last checked:** 30 Dec 2026
- **Code:** EditKaro, built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Start here: phase 2, the advert (a fresh window)
1. Read [NEXT.md](../../../../NEXT.md), "Rules for every window", and the task's "Result" (phase 1: the voice, is built). Work in your own copy of the code (`ek-047-2`).
2. Build steps 9 to 17 of the plan. **Nothing waits for the owner's recording:** build and try it with the ready voice Jahnavi. When his own voice is there (`python run.py myvoice` says so), the proof is made with it.
3. The proof is one advert of 30 to 60 seconds for the public Vishwakarma website, on the watch page, not posted. Tone: professional, light humour, nothing against a god image or a belief.
4. The graphics card is needed for the voice only (half a minute a line): look into `NOW.md` first.
5. The voice tool and the voices lie in `D:/EditKaro/tools/voice`, `maya-src` and `maya-m`: read and use them, change and delete nothing there. No voice file ever goes into a repo or to a service.

## Step 0: research again (always, before any code)
1. Search online for a newer or better voice model for Hindi and Hinglish that copies a voice, may be used for adverts, and runs on 4 GB. One to try beside today's:
   [svara-TTS, its voice-copying beta](https://huggingface.co/kenpath/svara-tts-voiceclone-beta) (Apache-2.0, about 10 s of voice, marks for feelings; its need for memory is not published).
2. Check that the facts below still hold: licences, sizes, the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research (28 Dec 2026)
- **The model of the demo video:** [Maya 2 Native](https://huggingface.co/maya-research/maya2-native), release 1.0 of 25 Oct 2026, weights and code Apache-2.0; one part (Mimi) is CC-BY-4.0 and wants its credit. 12 languages, Hindi and English among them; "English words inside Indic
  sentences vary by voice". 5 GB to download. Its page names Linux and a 12 GB card.
- **On the owner's computer it runs on Windows with 4 GB,** through our own loading in 8 bits: about 6 seconds a try (26 Dec 2026).
- **What it needs to copy a voice:** 3 to 10 seconds, clean, one person, and the exact words. So **a feeling is a reference of its own:** an excited line is spoken with the excited clip. Marks such as `[laughs]` and `[excited]` exist, but the makers call them "best effort".
- **Its terms ask** for the speaker's permission and to tell listeners. The 20 ready voices are "synthetic voice personas" (ten female with Jahnavi, ten male); the page doesn't say a word about adverts with them beyond Apache-2.0.
- **Permission by voice** is what others do too: Google wants the same person to read a [sentence of consent](https://ai.google.dev/gemini-api/docs/voice-replication.md.txt).
- **How an advert is built:** the problem in the first 3 to 5 seconds, the solution, it at work, a proof, one thing to do. The proof is what is most often missing. Never a walk through the menu. (Guides of makers of such videos, not a study.)

### What the demo video taught (26 Dec 2026)
- One clean clip of 8 seconds from a video beat everything from a live stream (quiet, unclear).
- Four tries for each line, then a choice by code: what the speech model hears against the text, and how near the voice is to the real one (his real pieces among themselves: 0.91 to 0.95).
- The copy talks slower than he does (he: 3.9 words a second): up to 15 % quicker at the same pitch, and the tone moved gently toward his microphone.
- The words must be his too: they were written after the way he talks in his review.

### The code today
- `D:\EditKaro\tools\voice\` (`maya.py`, `near.py`, `read.py`, `pick.py`, `his.py`), `maya-src`, `maya-m`: made for one video, paths written in. `near.py` uses another model's voice encoder (MIT).
- `docs/media/make_demo_video.py`: the demo, with its lines and scenes written in; `docs/media/demo/scenes.html`.
- `editkaro/capture.py`: a real page as a moving clip, but only around a quoted line. `graphics.py`, `jokes.py`, `assets.py` (stock clips with the user's free keys), the music and sounds, `polish`, `storyboard`, `watchpage.py`, `voiceonly.py` (a video from a voice alone: every second a picture). Most of an advert is there.
- `editkaro/voice.py` cleans a voice: another name is needed for this.

## The plan
One phase per window, a commit after every step.

### Phase 1: your voice, and Jahnavi
1. `docs/your-voice.md`: how to record (a quiet room, the phone a hand's width away, no music, one take), the lines below, the three questions, where to put it. Hinglish and English versions; a line for him and for her where Hindi differs.
2. `myvoice.py`, `python run.py myvoice <file>`: finds each line in the recording with the speech model (tries and mistakes in between are fine), takes the best try, cuts a clean clip of 5 to 10 seconds for each feeling, keeps its exact words in Devanagari for the model.
   It says what is missing or too noisy, with the one line to record again.
3. **Permission first:** no copy without the sentence of line 0, spoken by the same voice as the rest (the voice encoder compares). Another speaker's lines are left out and named. There is no switch for this.
4. **How you talk,** from the free answers: words a second, pauses, how the pitch moves, English words in between, favourite words, how a sentence starts. `output/my-voice/how-you-talk.md`, readable, for whoever writes the script.
5. The model behind a yes (`myvoice --get-model`: size and licence shown), in its own environment in the cache; the 4 GB way built in. A sample of three sentences in three feelings; "yes, that's me" switches it on. `myvoice --forget` removes the voice and all it made.
6. `say.py`: lines with a feeling in, one checked wav for each out (four tries, chosen as above). The owner's tool moves in here, without his voice.
7. **Jahnavi** is the one ready voice (his choice, 28 Dec 2026: no male one). She speaks when there is no voice of the user's own, or when they ask for her. The model's other voices are not offered.
8. Without an NVIDIA card: the honest sentence that the made voices don't work here, and the script to read.

### Phase 2: the advert
9. A skill `advert` and `python run.py advert <name> --site <link>`: a project with its brief (`advert.json`).
10. **Reading the website:** the pages that matter, its words, colours, logo and pictures; what it does, for whom, what it costs. A page behind a login is never opened: the user records it.
11. **At most five questions, once,** only what is still open. Then the content list (`your-shots.md`): for each part what to record, how (screen at full size, phone lying or standing, 10 seconds, one thing at a time), the file's name in `mine/`, and what is
    shown without it. It never blocks: "go on without" is an answer.
12. **The script,** in the way the user talks, 30 to 90 seconds, wide or tall: opening, solution, it at work, proof, one call. Each line with its feeling and its picture. **Every claim has its source** (a sentence of the site, or the user's words); no made-up customers, ratings or
    numbers. For the owner's own adverts his rule of tone holds: professional, light humour.
13. His yes to script and storyboard in one page. On autopilot: decided and written down, as in every edit.
14. **The voice:** the user's recorded reading if there is one (the clean cut takes the mistakes out), else the copy, else Jahnavi.
15. **The pictures:** the user's files first; then the site itself (`capture.py` gets a mode for a whole page: slow movement, a click shown, the part that is talked about closer); graphics; stock clips. A picture of an app that isn't there is never drawn as if it were real.
16. The edit by what exists (voice alone, polish, music, sounds, the critic, the saved video, the watch page). The line about the computer voice goes into the description.
17. The proof: an advert for the Vishwakarma website.

### The lines to read (a first version, made up; the builder adds the English ones)
| | Feeling | How | The line |
|---|---|---|---|
| 0 | your permission | clearly | Ye meri apni awaaz hai. Main EditKaro ko is computer par iski copy banane ki permission deta hoon / deti hoon. |
| 1 | normal | as to a friend | Dekho, baat simple hai. Subah chai banayi, phone uthaya, aur socha, aaj wo kaam khatam karke hi uthunga jo teen hafte se pada hai. |
| 2 | excited | it just happened | Arre yaar, ye toh kamaal ho gaya! Mujhe laga poora din lagega, aur ye paanch minute mein ho gaya. Paanch minute! |
| 3 | explaining | slowly, kindly | Pehle app kholo. Phir upar wale button par jao. Bas ek baar dabao, aur thoda ruko. Baaki sab wo khud kar lega. |
| 4 | joking | dry, no laugh | Haan haan, main toh bilkul time par aaya tha. Ghadi hi galat thi. Meri ghadi, meri marzi. |
| 5 | surprised | eyes wide open | Ruko ruko ruko. Ye kab hua? Kal tak toh yahan kuch bhi nahi tha! |
| 6 | serious | quietly, honestly | Sach bolun? Main teen baar fail hua. Kisi ne poochha bhi nahi. Phir chauthi baar, maine rukna band kar diya. |
| 7 | annoyed | not shouting | Bhai, kitni baar bolun? Ek form bharne ke liye paanch password! Kaun banata hai ye sab? |
| 8 | proud | standing up straight | Ye humne khud banaya hai. Zero se. Aur aaj, ye aapke saamne hai. |
| 9 | curious | a real question | Kabhi socha hai, ki hum roz ek hi kaam baar baar kyun karte hain? Shayad iska ek aasan tareeka ho. |
| 10 | inviting | with a smile | Toh der kis baat ki? Link neeche hai. Ek baar try karke dekho, pasand na aaye toh mujhe bolna. |

Then freely, about two minutes together, not read: What did you do yesterday? Explain your work to your grandmother. What was the funniest thing that happened to you lately?

## Tests
- `tests/test_myvoice.py`: lines found in a recording with tries and mistakes (made-up words with times), the best try, a missing line named, no permission = no copy, another speaker left out, `--forget` leaves nothing, no voice file ever in git.
- `tests/test_advert.py`: a small made-up website in a folder; every claim with its source, one without is refused; the content list; "go on without"; wide and tall; each voice in its turn.
- By ear: the owner's own recording after the document, blind against the copy from the demo video.

## Docs to update
`docs/your-voice.md` (new), `docs/usage.md`, `docs/installation.md` (the optional model), `docs/future-enhancements.md` (section 2: the voice part is built here), `docs/decisions.md`, `docs/test.md`, README, CLAUDE.md, CHANGELOG.md.

## Cost and risk
- Both phases are full windows. Phase 1 needs his recording and his ear at its end.
- The largest risk is a voice that sounds nearly like the person: people hear that at once. So a sample and a yes come before the first use, and reading the script oneself is offered first.
- A second risk is an advert that looks like every other one when only a link is given. The content list says so honestly, with what would help most.
- The model needs its own large packages: kept apart from EditKaro's, or an update of one breaks the other.

## Changes while building
Phase 1 (31 Dec 2026):
- **The voice model stays the one of the demo video.** Three newer ones were read about on 30 December and not tried; they are listed in EditKaro's `docs/research.md` for later, if somebody is not happy with the copy.
- **Clips are 3 to 10 seconds,** not 5 to 10: the short lines are shorter than that.
- **"Is it the same person?"** is answered by the small model that tells the speakers of a podcast apart (it is in EditKaro already), not by the voice tool's own part.
- **Numbers and English words:** the speech model writes numbers as digits, and the same English word once in English letters and once in Devanagari. So there is a number table and a list, `data/loan_words.txt`.
- **A clip whose words differ from its line is heard once more, alone.** The words of a clip have to be exact, and in a long recording a small word can be missed.
- **The sample runs as a program of its own:** the voice model needs the whole card.
