# Spec EK-043: The text animations creators use

- **Written:** 27 Dec 2026
- **Research last checked:** 27 Dec 2026
- **Code:** EditKaro, to be built on `develop`

Read [task.md](task.md) first: it says what is wanted. This spec says how.

## What we know
### The files
Twelve XML files, 1920 x 1080, 30 or 60 pictures a second, 1 to 2.5 seconds each. Each text is two copies on top of each other (a coloured one, one with a thick edge), moved by 2 to 5 key moments with curves
(`cubicBezier`, `elastic`), with motion blur, glow and a long shadow.

| Kind | Movements |
|---|---|
| Word by word | springs in from nothing; opens from a thin line; slides up and drops out; grows, tilts and falls away; zooms in and drops; flies in with a wave |
| Titles | turns in from both sides and springs; falls from above and below; a big swing with a shake; three words one after the other |
| Others | letters rise one by one; cinema bars close, the title flies in, the bars open |

- No official description of the format was found. One [open project reads such files](https://bli-aik.github.io/bevy_alight_motion/en/effects/easings.html) in another program and explains the curves.
- The fonts are only named in the files, not inside, and some of them cost money. Free ones that look alike and may be given on with a program: Bangers and Luckiest Guy
  ([open licence](https://fontsource.org/fonts/bangers/about)).

### The code today
`fundraw.py`: `motion()` has seven movements (scale, place, turn, see-through), `words_picture()` one look (bold, black edge), "words" always pops. Everything goes to Resolve as a clip with a see-through ground.

## The plan
1. `textmotion.py`: the curves (`cubicBezier`, `elastic`) and the twelve movements as plain tables of numbers, measured from the files; none of the files goes into the repo.
2. Drawing: motion blur (the average of a few pictures in between, only while it moves fast), glow, gradient, long shadow; letter by letter where the movement needs it.
3. Two comic fonts with their licence. Hindi letters keep today's font.
4. Which one when: a table by the kind of moment, in the editor's brief; `"motion"` and `"style"` in polish.json; never the same twice in a row; at least 60 % of its time a text stands still.
5. Cinema bars as a new `look`, with or without a title.
6. The teaser's label, place cards and the last card take the new movements.
7. A sample film and a sheet of pictures to compare.

## Tests
The curves against numbers worked out by hand; every movement starts outside or unseen, rests in its place and ends; a text never leaves the picture while it rests; the old way back gives the same pictures as before.

## Cost and risk
No new program. Drawing takes a little longer because of the motion blur: seconds for a video. The risk is too much of it: a video in which every text jumps is tiring. So the calm ones are the normal case.

## Changes while building
None so far.
