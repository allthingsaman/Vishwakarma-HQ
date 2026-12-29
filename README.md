<h1 align="center">Vishwakarma</h1>

<p align="center"><b>Seven AI tools that run a creator's channel, from the idea to the post.</b><br>
On the creator's own computer, in Hindi, Hinglish and English.</p>

<p align="center"><a href="https://allthingsaman.github.io/vishwakarma/"><b>The website: allthingsaman.github.io/vishwakarma</b></a></p>

A creator who talks to the camera, streams games or reviews films spends most of the week on work that is not
creating: cutting clips, editing, posting at the right times, reading numbers, finding the next idea.
Vishwakarma does that work. The creator records and decides; the seven tools do the rest.

*Vishwakarma is the divine architect of Indian tradition, the maker of tools and cities. "Karo" is Hindi for "do it":
ClipKaro, PostKaro, EditKaro, DesignKaro.*

## The seven

<table>
<tr>
<td align="center" width="33%" valign="top">
<a href="https://github.com/allthingsaman/ClipKaro"><img src="https://res.cloudinary.com/amanupadhyay1211/image/upload/f_auto,q_auto,w_600/v1793979523/Cheerful_Bluebird_Filmstrip_Sticker_ugg1n5.png" width="120" alt="ClipKaro's mascot, a bluebird snipping a film strip"></a><br>
<b><a href="https://github.com/allthingsaman/ClipKaro">ClipKaro</a></b><br>
A long video or a live stream in, short clips out: framed on the speaker, opening on the best line, captions word by word.<br>
<img src="https://img.shields.io/github/v/tag/allthingsaman/ClipKaro?sort=semver&label=version" alt="ClipKaro's latest version"><br>
<a href="ClipKaro/">Its tasks</a>
</td>
<td align="center" width="33%" valign="top">
<a href="https://github.com/allthingsaman/EditKaro"><img src="https://raw.githubusercontent.com/allthingsaman/EditKaro/main/docs/media/mascot.png" width="120" alt="EditKaro's mascot, a clapperboard straightening a tangled film strip"></a><br>
<b><a href="https://github.com/allthingsaman/EditKaro">EditKaro</a></b><br>
A raw recording in, a finished edit out: retakes cut, B-roll found, words, graphics and sounds added, finished in DaVinci Resolve.<br>
<img src="https://img.shields.io/github/v/tag/allthingsaman/EditKaro?sort=semver&label=version" alt="EditKaro's latest version"><br>
<a href="EditKaro/">Its tasks</a>
</td>
<td align="center" width="33%" valign="top">
<a href="https://github.com/allthingsaman/PostKaro"><img src="https://res.cloudinary.com/amanupadhyay1211/image/upload/f_auto,q_auto,w_600/v1794369701/png_style_sticker_illustration_no_background_tr_ihlxsr.png" width="120" alt="PostKaro's mascot, the bluebird as a postman"></a><br>
<b><a href="https://github.com/allthingsaman/PostKaro">PostKaro</a></b><br>
Posts clips and long videos to YouTube, Instagram and Facebook at good times, from the creator's own laptop, and reads the views.<br>
<img src="https://img.shields.io/github/v/tag/allthingsaman/PostKaro?sort=semver&label=version" alt="PostKaro's latest version"><br>
<a href="PostKaro/">Its tasks</a>
</td>
</tr>
<tr>
<td align="center" width="33%" valign="top">
<a href="https://github.com/allthingsaman/Advisor-Vidur"><img src="https://raw.githubusercontent.com/allthingsaman/Advisor-Vidur/main/docs/images/vidur.png" width="120" alt="Vidur, an old counsellor in a white turban"></a><br>
<b><a href="https://github.com/allthingsaman/Advisor-Vidur">Vidur</a></b><br>
An AI advisor in Telegram, on a free server: ideas from real numbers, honest advice, trends and jobs scouted, Instagram pages run by himself.<br>
<img src="https://img.shields.io/github/v/tag/allthingsaman/Advisor-Vidur?sort=semver&label=version" alt="Vidur's latest version"><br>
<a href="Vidur/">Its tasks</a>
</td>
<td align="center" width="33%" valign="top">
<a href="https://github.com/allthingsaman/DesignKaro"><img src="https://res.cloudinary.com/amanupadhyay1211/image/upload/f_auto,q_auto,w_600/v1795801456/Creative_Blue_Bird_Designer_Sticker_1_lczjjq.png" width="120" alt="DesignKaro's mascot, a bowerbird holding colour swatches"></a><br>
<b><a href="https://github.com/allthingsaman/DesignKaro">DesignKaro</a></b><br>
A website designer inside Claude Code: designs new pages, or audits and redesigns old ones, so they look made by a person.<br>
<img src="https://img.shields.io/github/v/tag/allthingsaman/DesignKaro?sort=semver&label=version" alt="DesignKaro's latest version"><br>
<a href="DesignKaro/">Its tasks</a>
</td>
<td align="center" width="33%" valign="top">
<br><br><b>🎬</b><br><br>
<b><a href="https://github.com/allthingsaman/TulikaAI">Tulika AI</a></b><br>
An AI filmmaker: a film from an idea. The story comes first; documentaries, ads and comics follow.<br>
<img src="https://img.shields.io/badge/status-planned%2C%20starting-blue" alt="Researched, the first tasks are written"><br>
<a href="TulikaAI/">The plan</a>
</td>
</tr>
<tr>
<td align="center" width="33%" valign="top">
<br><br><b>🧲</b><br><br>
<b><a href="Gravity/">Gravity</a></b><br>
Thumbnails that pull the eye and hold it: real pictures of the film or game, the creator's own face, checked at phone size before the creator sees them.<br>
<img src="https://img.shields.io/badge/status-new%2C%200.1.0-blue" alt="New, version 0.1.0"><br>
<a href="Gravity/">Its tasks</a>
</td>
<td width="33%"></td>
<td width="33%"></td>
</tr>
</table>

## How they work together

```mermaid
flowchart LR
    V["Vidur<br/>ideas, numbers, advice"] -->|what to make| C["ClipKaro<br/>short clips"]
    V -->|a brief| E["EditKaro<br/>the long video"]
    V -.->|later| T["Tulika AI<br/>videos made from nothing"]
    E -->|the teaser| C
    T -.-> E
    C --> P["PostKaro<br/>posts everywhere"]
    E -->|what the video is about| G["Gravity<br/>thumbnails"]
    G --> P
    E --> P
    P -->|views of every post| C
    N(("channel<br/>numbers")) --> V
    D["DesignKaro<br/>pages and screens"] -.->|designs| P
```

Vidur finds the idea, ClipKaro and EditKaro make the videos, Gravity makes their thumbnails, PostKaro posts them, and the numbers come back so the
next idea is better. The whole picture, and the lines that don't move: [VISION.md](VISION.md).

## How the work is done

Every real piece of work starts here as a **task** (what is wanted, in the owner's words) and a **spec** (the research
and the plan), before any code is written. After the owner's yes, a fresh Claude window builds it in the project's
own repo, and the task moves to `done/` with its result. Every spec starts by researching again, because the best tool
for the job changes from week to week. The method: [HOW-WE-WORK.md](HOW-WE-WORK.md).

## What is in this repo

```
README.md          this page
VISION.md          the whole family on one page
HOW-WE-WORK.md     task → spec → yes → build → done
_templates/        task.md and spec.md for a new task
ClipKaro/          each project: its page, and tasks/pending/ and tasks/done/
EditKaro/
PostKaro/
Vidur/
DesignKaro/
Gravity/
TulikaAI/          the plan and its phases
shared/            tasks that touch two or more projects
check.py           run before every commit: tasks, links, no keys
```

The code lives in each project's own repo (the links above). Built by one creator,
[allthingsaman](https://github.com/allthingsaman).
