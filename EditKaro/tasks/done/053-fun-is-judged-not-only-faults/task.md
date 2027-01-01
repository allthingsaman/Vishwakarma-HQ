# EK-053: a gaming video is judged by whether it is fun, and its jokes fit the video's own tone

- **Status:** done (1 Jan 2027)
- **Project:** EditKaro
- **Kind:** fix
- **Size:** big (two phases, one window each)
- **Asked:** 1 Jan 2027, in the chat: your review of the third video made from the stream of GTA 6, episode 2
- **Approved:** 1 Jan 2027, "with these changes, I am giving you a go ahead. I am approving EK053" (the changes: the last point under "What you want")
- **Spec:** [spec.md](spec.md)

## What you want
- "I don't say this video is live up to my expectation."
- About the written jokes (five you pointed at, with pictures): "the way of showing is good, but the jokes itself is not so much up to the mark." One of them "I also have to look closely to understand", one is "very layman and
  simple, doesn't make us laugh", and a clip with a character's name on it "doesn't make sense at all because the game sound is too low, so I didn't even hear what [she] was telling".
- "I don't know how these jokes are passed because I have told you to put a critic on that. Now, what kind of logic you have put on critic that it's giving 9.8 ... in this video there are lots of weaknesses."
- "You have uses less amount of clips."
- "This is the video mainly based on dual meaning jokes and adult jokes ... I think you are ignoring adult and dual meaning jokes, so you have to be intelligent enough to understand that as well, and then use similar kind of
  clips or jokes based on that." "You have to be open-minded about double meaning jokes and adult clips as well, depending on the situation, because I am not making video for kids."
- "For gaming video, we have to improvise on [the critic] ... the stranger gives 7.5 both times. So this stranger, we can give more priority here because 7.5 is not good. It should have to be 9.5."
- **Added with your yes (1 Jan 2027):** "Look for the adult humor, double meaning jokes, and controversial thing. I said you to don't hold back in any of my project, because these things is not something to worry about. They are
  opportunity ... if they can go viral. Don't treat them different like they are some taboo thing to add. We are not making videos for child ... But we keep a limit. We will not show fully naked things, pornographic content, a
  person under 18 in exotic way ... these three is all boundaries we have to follow." And: "when it will be completed, I want you to edit this video again and give it to me."

## Why
Looked up on 1 Jan 2027 in the code and in the video's own files:
- **The 9.8 never meant "funny".** The critic is the same one as for a film review. It looks for faults (a cut inside a word, a card over a face, a clip that shows the wrong thing) and takes points off for each. No fault
  left = about 10, also when no joke makes anybody laugh. It is a mark for "edited cleanly", shown as if it were a mark for the video.
- **The stranger's 7.5 counted for nothing.** It is shown on the watch page, but no step waits for it: the rounds of fixes end when the critic's mark is reached. A video can be finished at 9.8 and 7.5.
- **The stranger asks the wrong question of a joke.** It answers "does it fit this moment?" (`lands: true`), not "did I laugh?". Of your five, it called four fitting. A joke can fit and be flat.
- **The stranger can't hear.** It reads pictures and words. So it can't notice that a character of the game is too quiet, and a joke that answers a line nobody heard passes.
- **The writer, the judge and the stranger are the same head.** All of them are the same model as the one that wrote the jokes, so they share its taste. Research says such judges are mild with their own kind of text (spec).
- **The writer kept away from what the video is about.** EditKaro's rule "what it adds itself is no sexual picture or sound" was read far too widely: every written joke was steered to the sink, the landlord and the rent,
  although the scene, your own talk and your friends' laughing are all about flirting. The report even said so as if it were good.
- **Fewer clips, counted:** 9 memes in 7.5 minutes (1.2 a minute). The videos you liked have 1.5 to 3.3 a minute. Three memes went out in this video's rounds of fixes because a stranger said so, and nothing came in their
  place. Ten of the 21 written jokes are the same form (messages on a phone).
- **The game's voices were lifted by hand for this video, and not enough:** you still could not hear the line before the clip.

## Done when
**Phase 1: the judges**
- **A gaming video made to entertain has two marks, told apart:** "clean edit" (today's critic, unchanged) and **"fun"**. The fun mark is the one that decides, with your 9.5 as the goal; every place says which is which.
- **The fun mark is added up by code from single answers,** as the critic's is, never one number a helper feels like: for every joke and clip "I laughed / I smiled / nothing / I didn't get it", for every stretch "I waited".
- **Three strangers instead of one,** each fresh and with another taste (one of them came for exactly the cheeky humour of such a video). A joke that two of them meet with "nothing" or "didn't get it" goes out or is written
  again; it is never kept because it "fits".
- **They know what could not be heard:** code measures every line of the game that a joke leans on. Too quiet, or your own talk lies over it = the joke is marked before anybody judges it, and `polish --check` says so.
- **Your own verdicts are the measure:** the five jokes of this review go into the list of jokes you refused, with your words. The proof that the new judges work: **on this very video, without being told, they call at least four
  of your five weak, and its fun mark comes out clearly under the marks of the videos you liked.** If they don't, the phase is not done.
- **An honest end:** when the rounds are over and the fun mark is under 9.5, the report says so in its first lines, with the weakest places. No mark is rounded up.

**Phase 2: the writer**
- **The video's tone is found first and written down** (what it lives from: here flirting and double meanings; in another one fear, or bad luck). Written jokes, clips and sounds are then chosen in that tone.
- **Adult humour is looked for, not only allowed:** double meanings, cheeky clips and sounds and controversial jokes, also from EditKaro itself, treated like every other joke: the only question is whether it is funny here.
  Your three limits, for every video: nobody fully naked, nothing pornographic, nobody under 18 in such a way.
- **A fix never thins the video:** when a clip goes out in a round, its place gets another one or the reason why none fits. The count is told beside your earlier videos (no number as a rule).
- **The game's voices are heard by themselves:** what was done by hand here becomes EditKaro's own step, and stronger: a line of the game that the story or a joke needs is as clear as your own voices, or it gets its words on
  screen.
- **The third video of that stream gets its jokes and clips made again with all of this,** and stands on the watch page with both marks.
- EditKaro's tests pass, with new tests for each point (made-up examples).

## The way back
- Settings: `"fun_score": false` = one mark as before, one stranger who only tells; `"adult_humour": false` = EditKaro adds nothing with a double meaning itself (your own words always stay); `"game_voice": "as recorded"`.
- Only videos begun after the build follow it; the finished ones stay as they are.

## Not in this task
- The critic for film reviews and every other kind of video: unchanged.
- Thumbnails (Gravity, on hold until your examples come).
- Showing the finished video to real viewers and learning from what they did: that is SH-004, built.

## Result
- **Two marks, told apart everywhere:** "clean edit" (the critic, as before) and "fun". Three fresh strangers with three tastes watch the video (one loves memes, one came for cheeky humour, one wants the story). For
  every joke and clip they say one of four words (laughed, smiled, nothing, lost), and where they waited. Code adds that up; nobody gives a mark himself.
- **The proof you asked for:** the new judges watched your refused video without being told anything. Of the five jokes you pointed at, they met four as you did; at the fifth all three smiled. Its fun mark was 4.1, and 5.8
  for a video you liked. The old critic had given both 9.8 and 9.9.
- **What the video lives from is written down first** (here flirting and double meanings), and jokes, clips and sounds are chosen for that. Cheeky jokes are jokes like any other, with your three limits. A shelf of 58 such
  clips, songs and sounds is there; each one is used only after its pictures were looked at, and never one with a child in it.
- **The game's voices are heard:** where nobody in the room talks, they are lifted by themselves (a line that lay 27 dB under your voices lies 5 dB under them now). A line you talk over is told to whoever writes the jokes, and its
  words can stand on the picture.
- **A joke that goes out leaves no hole unseen:** the check names the place, until something better stands there or a reason why not.
- **Small things:** a clip can play only its last words; somebody cut out at the waist stands on the picture's lower edge.
- **The way back,** one by one: `"fun_score": false`, `"strangers"`, `"adult_humour": false`, `"game_voice": "as recorded"`. Videos begun before stay as they are.
- Built in 5fc4801 to 9dbfa79 on `develop` (local, not pushed). Tests: the whole suite on 9dbfa79 (1 Jan 2027): 123 files, 3,021 tests, none failed, 1 skipped.
- **The video made again:** 5:13 instead of 9:25. Where the strangers waited is cut out, the game is louder and its key lines stand on the picture, and there are about two clips a minute instead of one.
  - "Clean edit" 9.8. "Fun" 6.2 at the first look and **6.5 at the second** (the refused version: 4.1). **The goal of 9.5 is not reached.**
  - The 6.5 was given before the last changes: 19 of the 25 weak places they named are cut out or changed since. Nobody has marked that last version; they look twice at most, and again only when he asks (`fun <project> --watch`).
  - What they laughed at most: our own written jokes (18 of 66 looks), far more often than at a well-known clip (8 of 126). That stands in the guide and in what the editor reads now.
- **Not tried:** judges that are another model than the one that writes. The research says a model is mild with its own kind of text; the four words and your own verdicts as the measure work against that, but not fully.
