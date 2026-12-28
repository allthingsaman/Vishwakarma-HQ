# EK-042: Autopilot: one word, no questions

- **Status:** done (28 Dec 2026)
- **Project:** EditKaro
- **Kind:** feature
- **Size:** one window
- **Asked:** 27 Dec 2026, in the chat, after the first stream videos
- **Approved:** 27 Dec 2026, "yes, make it the fixed rule for streams"
- **Spec:** [spec.md](spec.md)

## What you want
- A video from a live stream is made without questions, always.
- "Decide everything on my behalf" in one word, so it can be shown as a feature.
- The same word for a raw video, for whoever trusts EditKaro that much: "a time come when EditKaro will be self-sufficient, that we don't have to review and all, it will just give the better and
  the best output at single go".

## Why
The first stream videos were made in one night without a question, and that was right. But it happened because of one message, not because of a rule: nobody could have known which words do it.

## Done when
- "Edit this stream: (link)" ends in a finished video and one message, with no question on the way.
- "Edit this video on autopilot: (path)" does the same for a raw recording, as a full edit.
- "Show me the list first" / "ask me" brings the questions back.
- A yes EditKaro gave itself is never kept as his.
- The video can't be saved while a check is missing.
- The project's own tests pass, with new ones for this.

**Decided for him** (say it, and it changes):
- The word is **"autopilot"**. "Decide everything for me", "ask me nothing" and "sab khud kar lo" do the same.
- With the word, "edit this video" means the full edit, not only the mistakes out.
- The video file is saved by itself (else only when he asks); the DaVinci Resolve files are made too, but Resolve doesn't open by itself.
- Never decided without him: deleting, posting, anything that costs money, a licence, a login, a rule for the next videos, the blur of his room.
- A stream with under five usable minutes gives no video; he is told why.

## The way back
Settings `"autopilot": false`; for one video "ask me".

## Not in this task
Posting by itself. A picture or a short film of the feature for the README: together with the next demo pictures.

## Result
Built on 27 Dec 2026 on `develop`. **The proof:** in the night of 27 to 28 Dec 2026 eight videos of 10 to 12 minutes were made from his streams without one question, each with its list of what was decided for him
(`autopilot <video> --report`) and what to look at before the upload.
A raw video on autopilot is not tried before the release (his word, 27 Dec 2026): he does it himself later, and until then the README says that it is new.
