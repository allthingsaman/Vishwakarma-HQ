# EK-043: The text animations creators use

- **Status:** approved, being built
- **Project:** EditKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 27 Dec 2026, in the chat, with twelve preset files of a phone editing app
- **Approved:** 27 Dec 2026, "yes, I approve EK-043, build it tonight"
- **Spec:** [spec.md](spec.md)

## What you want
"Some of XML files for the effect which most of the gaming creators use, or in general creators also use that. See if we can also use that, or our software EditKaro already has that capabilities.
See where we can fit this if it is useful."

## The answer
- **What the files are:** twelve moving texts. Six ways a subtitle comes in word by word, four opening titles, one "text rises letter by letter", one with cinema bars.
- **Does EditKaro have it?** Partly. Its jokes and words can pop, rise, slide, wobble and pulse, always in one font with a black edge. What it lacks is what makes these look professional: the spring at the
  end of a movement, motion blur, glow, a coloured gradient, comic letters, words that turn while they fly in, cinema bars.
- **Can the files be used as they are?** No, only that app can play them. But they are readable: every position, time and curve is a number. EditKaro can do the same movements itself.
- **Where it fits:** the written jokes, one exchange word by word, the text on a frozen picture, "COMING UP" in the teaser, the title after the beep, place cards ("Thodi der baad"), the last card; the cinema bars on a
  suspense or hero moment. Captions of vertical videos too.

## Done when
- The twelve movements are in EditKaro, chosen by the moment: a hard one for shock, a soft one for a dry line, bars for a hero moment. Not the same one every time.
- A short sample film shows all of them, one after the other, beside the file it was learned from.
- A text stays readable: it stands still for most of its time, and never covers your face.
- The old look is still there, and finished videos stay as they are.
- EditKaro's own tests pass, with new ones for this.

## The way back
Settings `"text_motion": "simple"`: the movements of before.

## Not in this task
Reading any new file of that app by itself ("learn this one too"): a second step, if you find more packs you like.
