# TA-002: The story desk: you give an idea, Tulika writes the story, you say yes

- **Status:** waiting for yes
- **Project:** TulikaAI
- **Kind:** feature (the first app code)
- **Size:** one window
- **Asked:** 29 Dec 2026, in the chat, after the research (TA-001): "let's prepare the task only"
- **Approved:**
- **Spec:** [spec.md](spec.md)

## What you want
- "I will give it the idea about my filmmaking, and it will just make my idea and make the video out of it."
- Your fixed rule: the story is written first, you read and approve it, and only then is any picture made.

## How it will work
1. You open Claude in the TulikaAI folder and say your idea in one or two lines. No idea yet? "Give me three ideas."
2. Tulika asks at most three questions, only about what is missing (how long, which feeling, for whom).
3. It shows the film in two sentences: who, what they want, what is in the way. You can turn it here, before anything long is written.
4. It writes the whole story in Hindi or Hinglish: every scene, every spoken line, what is heard. A second, fresh reader who doesn't know the idea says where it is boring or unclear, and Tulika repairs that.
5. You read it on one page. You say what to change ("scene 3: she should say no"), or "yes".
6. Without your yes, nothing after it can start. If a line is changed later, Tulika asks you again.

## What I need from you
- **Your first story**, one or two lines (or "give me three ideas").
- **The order:** stories first, then documentaries, then ads and comics. Suggested: yes.

## Done when
- One story of yours is approved, 60 to 90 seconds long when it is read aloud.
- A command that would come after the story refuses to start without your yes, and again after a changed line.
- Tulika's own tests pass.

## The way back
The previous commit: there is no app before this task.

## Not in this task
- Any picture, voice or sound: [TA-003](../003-rough-film/task.md) and [TA-004](../004-first-film/task.md).
- Documentaries, ads and comics.

## Result
