# EK-043: The text animations creators use

- **Status:** done (28 Dec 2026)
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
Settings `"text_animations": "simple"`: the movements of before.

## Not in this task
Reading any new file of that app by itself ("learn this one too"): a second step, if you find more packs you like.

## Result
Built on 27 Dec 2026 and joined into `develop`.
- **Twelve movements,** each learned from one of your files: spring, open, slide, float, zoom, wave, corners, cross, sides, swing, letters, cinema. With motion blur and a spring that comes to rest.
- **Six looks:** as before, yellow comic letters, fat letters with a long shadow, a glow, a gradient, wide film letters.
- **Two new things:** a big title (a small line above it, and the picture can close behind it) and the black bars of a film.
- Used on written jokes, single words, the words on a frozen picture or a black card, titles and the last card. The moment decides; a text stands still for most of its time and never lies on your webcam.
- Finished videos and texts without a movement look exactly as before.
- Tests: 25 new ones, 2,295 in all, no failure. A sample film shows all twelve over your own game, each with the name of the file it was learned from.
- **After your review the same evening** ("it simply just pop up with some text with some random font, some black border ... we could do really better than that"): the written jokes are now drawn as the
  thing they talk about. 29 designs: a lab report that gets its stamp, a bill whose total comes last, breaking news, a driver's rating, a wanted poster, a framed picture with a garland for the biker who did
  nothing, phone messages, a search box, an error window ... and new letters where nothing fits. Names on memes are small yellow tags. The sound falls with the stamp.
- No rule any more about how close memes may come ("don't hold back"): the moment decides, the story stays clear.
- **Repaired while the first videos were made with it** (28 small things, each in EditKaro's `CHANGELOG.md`): a call shows who rings whom, second lines are larger (the punchline often stands there), small cards on the last
  picture are larger, a drawn clock counts "4.79" and not "04:79".
- Not done, on purpose: the small "COMING UP" in the teaser's corner stays still, and captions of vertical videos keep their own look.
