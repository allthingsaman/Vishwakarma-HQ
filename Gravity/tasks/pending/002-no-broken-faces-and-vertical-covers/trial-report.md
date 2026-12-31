# GR-002, phase 1: what the trials showed (31 Dec 2026)

**The question:** can this laptop (a 4 GB graphics card, 14 GB of memory) give a known face a new feeling and still be the same person by measure?

**The answer: yes.** Moved, not drawn. Shock, anger, a grin and fear on two game characters and on the owner: each about half a second, 1.5 GB on the card. All 16 are the same person as the picture they were made from
(0.82 to 0.95; the mark is 0.75 to 0.77). A harder test, against the person's *other* real pictures, is passed by 7 of the 12 that can be tested so; the rest are 0.01 to 0.06 under. Real people who shout or laugh do the same.

No thumbnail was made. The tools have no names here; they are in `private/`.

## How it was measured
- **The number:** Gravity's new `alike` command (a small face-match model, cosine). 1 = the same picture, another character 0.34 to 0.43. The mark is the lowest number the person's own real pictures give among each other,
  never under 0.75: the hero 0.77, the owner 0.75, the boss 0.75 (the floor: only one clear official picture).
- **Two numbers for every face:** to the picture it was made from, and to the *other* real pictures (the harder one).
- **The ruler wobbles:** the same picture, cut or sized a little differently, moves by 0.02, at worst 0.05. The mean of six looks at the face moves half as much at worst; trial B uses it.
- **What a real feeling costs:** real people on video, their calm frame against their own strong frame: 0.62 to 0.92. So a moved face at 0.71 against another picture is not proof of a stranger; it is a reason to look.
- **The feeling:** the 20 pictures (16 moved, 4 untouched) at phone size, mixed, without names; the answers were written down before the key was opened. **It was the builder who looked, not a fresh helper.**
  A numbered sheet is ready for a fresh look. An expression model gave a second opinion.

## Trial A: the face mover
| Face | Feeling | To its source | To the other real pictures | Mark | Read blind as | Passes |
|---|---|---|---|---|---|---|
| hero, head turned | shock | 0.90 | 0.78 | 0.77 | shocked | yes |
| | anger | 0.88 | 0.72 | 0.77 | made again, not read blind yet (*) | by the source; look |
| | grin | 0.86 | 0.71 | 0.77 | a big sly grin | by the source; look |
| | fear | 0.94 | 0.78 | 0.77 | afraid | yes |
| hero, from the front (a small picture, 405 px) | shock | 0.82 | 0.72 | 0.77 | shocked | by the source; look |
| | anger | 0.89 | 0.73 | 0.77 | angry, arguing | by the source; look |
| | grin | 0.93 | 0.76 | 0.77 | grinning, a little forced | by the source; look |
| | fear | 0.92 | 0.82 | 0.77 | scared | yes |
| boss | shock | 0.90 | dark glasses, cannot tell | 0.75 | shocked | by the source |
| | anger | 0.87 | cannot tell | 0.75 | furious | by the source |
| | grin | 0.88 | cannot tell | 0.75 | a mean laugh | by the source |
| | fear | 0.93 | cannot tell | 0.75 | alarmed | by the source |
| the owner | shock | 0.89 | 0.78 | 0.75 | shocked | yes |
| | anger | 0.82 | 0.81 | 0.75 | angry, disgusted | yes |
| | grin | 0.85 | 0.81 | 0.75 | a big toothy grin | yes |
| | fear | 0.93 | 0.84 | 0.75 | scared | yes |

(*) The first try had a closed mouth and was read as "tense, uneasy": **failed**, too tame (0.95). The stronger one shouts; the expression model says anger, 0.91.

- **Time and memory:** loading 1.3 to 2.6 s, then 0.4 to 0.6 s a picture, 1.5 GB on the card. On the processor alone: 9 s a picture. It always fits.
- **The head turned** 20 degrees to either side, or up and down by 10: 0.86 to 0.97 to the source, 16 of 18 also pass the harder test (the turned hero misses it by 0.01 and 0.03). This is the best result of all. So the head can be turned to fit the drawn body.
- **A small face** (90 px wide): shock still read by the expression model (nobody looked blind), 0.89 (hero) and 0.84 (owner) to the source.
- **Not tried:** a hand in front of the face; more than 20 degrees; glasses at a strong turn were looked at only at 20.
- **Where it is weak:**
  - too strong looks rubbery (the jaw too long, the eyes too round);
  - it invents the teeth. For the owner's big smile his real photo is better;
  - it adds no wrinkles of its own;
  - the grin of the turned hero is a bit sly, and the boss's head gets a little wider in shock;
  - it gives a head of 512 px, so it needs the lift of trial B.
- **Where the feelings come from:** a neutral stranger drawn by Gravity's own picture model, once calm and once with each feeling. The difference between the two is the movement. Nobody else's picture is needed.
- **Licences:** the mover's code and weights: MIT. Its usual face finder may not be used on a channel that earns money: **not fetched, not loaded**. Instead the free finder Gravity has already (MIT), then the mover's own
  point model (MIT). The number: Apache 2.0. The expression model: Apache 2.0.

## The fresh look (31 Dec 2026, a helper that saw only the numbered sheets, no names, no key)
- **The feelings:** 20 of 20 read as meant, 11 of them for sure. Not sure: all four fears ("could be shock"), three of the four calm faces, and two of the owner's (his grin could be pain, his anger could be strain).
- **Natural or not:** three of the four shocks look pulled or rubbery (a dark mouth without teeth, the chin too long), and so do the owner's anger and grin. Best: the boss's grin and anger, the hero's anger.
- **What follows for phase 2:** shock and big smiles are moved less, or a real picture with teeth is used; fear needs more than the face (a hand, the light, the scene), because the face alone reads as shock.
- **The sharper picture:** quality lift 2 best in all four rows; its "only the fine detail" form is as good as it to the eye. Lift 1 worst in three rows (loose hairs, leather skin), today's enlarging without a lift worst in one.

## Trial B: a sharper picture without a new face
Four faces made four times bigger. "Falls by" = the change of the number to the person's other real pictures, mean of six looks. A pass: less than 0.03, and picked as the sharper one.

| Way | Old game picture | The owner's photo | Moved hero | Moved owner | Seconds | On the card | Skin, hair, eyes at full size | Verdict |
|---|---|---|---|---|---|---|---|---|
| today's enlarging | 0.00 | 0.01 | 0.00 | **0.03** | 5 to 6 | 1.3 GB | smooth, like plastic | no |
| today's enlarging and a very light redraw | 0.01 (strength 0.12), **0.04** (0.20) | 0.00, **0.09** | not tried | not tried | 25 to 30 | the picture model's | soft; at 0.20 it is another man | no |
| quality lift 1 | 0.00 | **0.03** | 0.01 | 0.00 | 54 to 140 | 3.9 GB, just fits | sharp, but loose hairs on the cheeks and leather skin | no |
| quality lift 2 | 0.02 | 0.00 | 0.02 | **0.03** | 17 to 36 | 3.3 to 3.6 GB | natural pores, fine hair, clear eyes | nearly |
| **quality lift 2, only its fine detail laid over the original's shapes** | 0.02 | 0.00 | 0.00 | 0.01 | the same | the same | the same | **yes** |

- With one look instead of six the winner falls by 0.013, 0.010 and 0.034, and gains 0.016: once just over the line, inside the wobble of the ruler.
- The owner's photo had a real large version to compare with: 0.99 the same person.
- Picked blind (again by the builder): lift 2 in all four rows, either form. A numbered sheet is ready.
- **Not tried:** the lift over a whole finished thumbnail. The size fits (a picture of 2048 x 2048 ran), but small faces inside a big scene were not measured.
- **Licences:** lift 1 Apache 2.0, lift 2 MIT, the program that runs them MIT.

## Trial C: not done
Only meant for the case that A fails for both faces. Its 7 GB were not downloaded.

## The join (built into Gravity, off)
Four switches of `headset`: the photo's own shirt taken out by its colour, longer fades, drawn fingers in front of the hair, less colour. All off gives the picture of 0.3.0 dot for dot (a test, and three real scenes).
With them on, the blue shirt at the jaw and the blue line at the chin are gone on both game characters, without cutting by hand.

## What phase 2 can build on this laptop
| Box | Now? | Why |
|---|---|---|
| 1. The gate | **yes** | the number is built. It is not enough alone: two *drawn* lookalikes of this morning got 0.79 and 0.80. So: number, and a blind look, both |
| 2. Official pictures of a game | **partly** | fetching and sorting by feeling and size: yes. But some characters have one clear picture; then only the number to that one counts |
| 3. The feeling for the idea | **yes** | a real picture first, else the mover; the strongest setting that still passes, half a second a try |
| 4. The four join changes as the normal way | **yes** | built, needs the switch turned on. The head turned like the body: yes |
| 4. The head lit like the body | **partly** | colour, grain and sharpness: yes. A strong new light from one side was not tried; that is the open risk |
| 5. The scene writer | **yes** | words, no card needed |
| 6. The quality step | **yes** | lift 2 with "fine detail only", 17 to 36 s a head |
| 7. The critic that knows the video, 9.5, three rounds | **yes** | no card needed |
| 8. Real actors stay real stills | **yes** | nothing new needed |
| 9. Three versions, the test's result into the lessons | **yes** | |
| 10. The proof | **can be made**, not promised | see below |
| A known face drawn from nothing | **no** | not with the picture model there is. The newer one was not tried |

## What that means for the 9.5
- **The faces are no longer what stops it.** This morning's three got 4, 5 and 5.5 for six reasons. Fixed now: the shut mouth, the line at the jaw, a soft head. Partly: flat light, the wrong place (only as good as the place's
  official pictures). Not a matter of tools: a joke that is too small to read, a scene without its number. That is the idea and the layout, boxes 5 and 7.
- **What 9.5 needs beyond these trials:** light on the head that fits the scene; the real place of the game; one clear idea that reads at phone size; a critic who is told what the video is about and says no.
- **Honest:** nobody measured a finished thumbnail in this round, so 9.5 is not proven. What can be promised is the rule: under 9.5 Gravity says what is missing and shows nothing.

## For the one who builds phase 2
- Use the number to the source as the gate for a *moved* or *sharpened* face, and the harder number as "look twice" (`alike` says so by itself). For a *drawn* face only the harder number counts, and a look.
- Near the mark, take the mean of six looks (three sizes, mirrored); the mark must then be made the same way (hero 0.79, owner 0.81).
- Eyes and brows, and mouth and cheeks, need separate strengths. A wide open mouth in anger costs the most likeness.
- Move first, lift after, join last.

## Open question
May phase 2 be built tonight?
