# Spec EK-032: Documentaries (a voice, and the pictures tell the story)

- **Written:** 26 Dec 2026
- **Research last checked:** 26 Dec 2026
- **Code:** EditKaro's repo, built on the `develop` branch

Read [task.md](task.md) first: it says what is wanted. This spec says how.
It is a plan, not a contract: if you find a better way while building, take it and write it under "Changes while
building", with why. A change to *what* the task does (not *how*) needs the owner's yes first.

## Step 0: research again (always, before any code)
Tools change from week to week, and this spec may be older than the newest ones.
1. Search online for anything newer, better or simpler than what this spec picked since "Research last checked": historical borders, museum searches,
   map drawing.
2. Check that the facts below still hold: versions, licences, addresses, and the code as it is today.
3. Better way found? Take it, and write it under "Changes while building" with the source.
4. Put today's date in "Research last checked".

## What we know
### Research
**The ground of a map: Natural Earth** (coasts, rivers, lakes, cities, today's countries).
- Public domain: "No permission is needed", crediting is "unnecessary" (https://www.naturalearthdata.com/about/terms-of-use/). The files as GeoJSON:
  https://github.com/nvkelso/natural-earth-vector/tree/master/geojson (land 10 MB, rivers 7 MB, lakes 5 MB, places 19 MB; the coarser 50m land 1.6
  MB).
- It draws borders as they are held on the ground, and has files from a country's own point of view
  (https://www.naturalearthdata.com/about/disputed-boundaries-policy/). **India's is `ne_10m_admin_0_countries_ind.geojson` (13 MB).** Tried on 26 Dec
  2026 with seven points (Gilgit, Skardu, Muzaffarabad, Siachen, Shaksgam, Aksai Chin, Tawang): all seven are India in this file; in the usual file
  only Tawang is. **Not checked:** the line itself against the Survey of India's map.
- The law: publishing a map of India that does not match the Survey of India's is punishable with up to six months, a fine, or both; only the
  government can bring the case (Criminal Law Amendment Act 1961, section 2(2), put in by Act 9 of 1990:
  https://www.mahapolice.gov.in/uploads/acts_rules/TheCriminalLawAmendmentAct,1961.pdf). This is a summary, not legal advice.

**Old borders: Cliopatria** (https://github.com/Seshat-Global-History-Databank/cliopatria, article https://doi.org/10.1038/s41597-025-04516-9).
- Licence of the data: CC BY 4.0 (its `LICENSE.md`; Zenodo says the same). So paid videos are fine; the credit, the link and "changed" are a must.
- One file, `cliopatria.geojson.zip`, 47 MB (177 MB unpacked), version v0.2.2 of 25 Nov 2026: 13,246 shapes, each with `Name`, `FromYear`, `ToYear`
  (minus = BCE), `Area`, `Type` (`POLITY`, or `RELATION` for "subject to"), `Wikipedia`, `Wikidata`.
- Looked into on 26 Dec 2026: "Ottoman Empire" 135 shapes from 1305 on, "Mughal Empire" 51, "Maratha Empire" 27, "Vijayanagara Empire" 13, "Maurya
  Empire" 6. Enough for a map that grows.
- **Its limits, by its own authors:** it "does not currently encode possible border uncertainty and territorial disputes"; the shapes were redrawn by
  hand from atlases; states under 5,000 km² or 50 years are mostly missing; the years are samples. Example: the Mughal shapes start in 1529, not 1526.
  **So the file gives shapes, never dates.** Dates come from what he says and its proof.

**Second choices**
- `historical-basemaps` (https://github.com/aourednik/historical-basemaps): GPL-3.0, "work in progress", one file per year, with a field for how sure
  a border is. The GPL on map data is unclear for a video. Only to compare.
- CShapes 2.0 (1886 to 2019): its records name non-commercial licences (https://geo.btaa.org/catalog/b23a624e-f1ab-4989-8c94-f99f6e6fa414).
  **Not used:** his videos can earn money.
- OpenHistoricalMap: CC0 unless a feature says otherwise (https://wiki.openstreetmap.org/wiki/OpenHistoricalMap/Reuse). Good for one road or one city
  wall, not for whole empires. Read each feature's licence.

**Old pictures without a key** (each address tried on 26 Dec 2026)

| Source | What it gave | What to know |
|---|---|---|
| Wikimedia Commons (in EditKaro already) | "too busy" at the first try | EditKaro waits and asks again. Only standard widths: 1280, 1920, 3840 (https://www.mediawiki.org/wiki/Common_thumbnail_sizes); other widths can be refused |
| Cleveland Museum of Art, https://openaccess-api.clevelandart.org/ | "mughal": 1,414 works; sizes 900, 3,400 and 8,000 pixels | CC0 when `share_license_status` is "CC0"; no key |
| The Met, https://metmuseum.github.io/ | works | the old search address was switched off on 1 Oct 2026: use `/public/collection/v1.1/search`; take only `isPublicDomain: true`; no key |
| Rijksmuseum, https://data.rijksmuseum.nl/search/collection | "Agra": 90 works | no key; the picture and its licence need a second and third request: **not tried** |
| Smithsonian | "no api_key" | a free key: later, only if the others are not enough |
| Art Institute of Chicago | refuses programs (403) | leave it out |

**Old films:** the Internet Archive is in EditKaro already. `licenseurl:http*publicdomain*` in its search keeps what is marked free
(https://help.archive.org/help/search-a-basic-guide/). The mark is made by whoever uploaded it: a hint, not proof. EditKaro warns, he decides.

**YouTube:** "Image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value" cannot earn
money (https://support.google.com/youtube/answer/1311392). His own voice and his own story are what makes the difference. Say it once in the docs.

### The code today
- `ingest.py` `describe()` (148): a file without a picture stops the program (151-152). Dozens of places read `width`, `height`, `fps` or V1 of the
  recording (`cut.py`, `export.py`, `polish.py`, `critic.py`, `reader.py`, `bgblur.py`, `storyboard.py` and others).
- `common.py` `GENRES` (324) has `documentary`; the playbook has five lines ("documentary (storytelling)"); `docs/knowledge/genres.md` section 8 has
  more.
- `polish.py` `kenburns()` moves a photo slowly, only when the style card or `"still_motion"` says so.
- `graphics.py`: 12 kinds, each one page in `assets/graphics/` played picture by picture (HyperFrames, Node). A page loads nothing from the internet,
  and it stays so: Python puts the map into the page's own folder. `make()` keeps what is already drawn.
- `assets.py`: `wikimedia()` (1280 wide), `archive_search()`, stock videos. `broll.py` `search_item()`: people and paintings go to Wikimedia first, a
  place or a thing to stock first; `OLD_MATERIAL_YEAR` keeps the Internet Archive for old films only.
- `.claude/agents/editkaro-broll-planner.md`: "Never cover a line just to fill time", and lines where the face stays. For a voice alone both are
  wrong.
- `proof.py` is the pattern for "every fact has its page": the reader's mark, a card on the storyboard, a helper that finds the source.

### The evidence
None of his own yet: no documentary was edited. The demo he saw was a short tutorial, which looked like one to him.

## The plan
### Phase 1: a voice alone, and every second covered
1. **A carrier picture.** `ingest` takes `.wav .mp3 .m4a .flac .ogg .aac` (and a video file without a picture). It makes one plain dark video of the
   same length (1920x1080, 30 fps) with his sound in it, unchanged, in the project's folder. Every later step works as it is. project.json gets
   `"voice_only": true` and `"genre": "documentary"` (another genre when he says one). Several parts and `--from/--to` as today. Vertical when he
   asks.
2. **Nothing asks for a face:** the reader's pictures, `gestures`, `seen`, the blur question, his face in the middle, face lines and corner looks are
   skipped with one line. Find them with a test that runs each command on a made-up voice project.
3. **The plan covers everything.** A part of its own in the planner's input for `voice_only`: one picture per thought, 3 to 9 seconds, no `keep_face`;
   kinds mixed; the same picture twice only on purpose. Code checks the result (`uncovered()` beside `broll.check_plan`): every stretch over 0.3
   seconds without a picture is listed.
4. **Holes are filled in this order:** the picture before stays longer (up to 9 s), another part of the same picture (a detail), a date or name card.
   What is left is a red card on the storyboard with a box for his link or file. Never black in the finished edit.
5. Photos always move for this genre, in and out by turns, towards what the line is about.

**Done when:** a made-up 60-second voice file goes from `ingest` to `export` with no black picture, and a normal video gives the same files as before.

### Phase 2: old sources first
6. `"history_first": true`, only for the genre documentary: Wikimedia, Cleveland, The Met, (Rijksmuseum), the Internet Archive, then stock (a place
   today), then YouTube. New functions beside `wikimedia()`, same shape of answer. Pictures 1920 wide or more, 3840 when the picture moves in close.
7. The judge gets the picture's year and its text. It says when they don't fit: "painted about 1580, 130 years after the siege". That goes on the
   storyboard, it blocks nothing. A scene from a film shows the film's name and year while it is seen (as today), so nobody takes it for real.
8. **Credits:** every picture's credit line is kept; `post` puts those that need one (CC BY, CC BY-SA) in the YouTube text, one line each.
9. **People of a faith who are not to be pictured:** for a prophet or a Guru no picture is chosen by itself. A place, a building or a manuscript
   instead, and one question to him.

**Done when:** for ten made-up places (a painter, a siege, a palace, a coin ...) at least seven get a free old picture, each with year and credit.

### Phase 3: dates, places and years
10. Graphic `when`: "1453 · Constantinople", 2 to 4 seconds. Only a date or place he says, or one from an accepted proof.
11. Graphic `years`: a line with 3 to 8 points; it moves to the point he names. Points come from his words; far-apart years keep true distances, or
    the line shows a break. The same line can come back later in the video, further along.
12. The reader marks dates and places (`when`), the storyboard shows the cards, checks as for every graphic.

**Done when:** both are drawn in 16:9 and 9:16, in his brand colours, and a wrong order of years is refused with a clear message.

### Phase 4: maps with a source, and the trial
13. `maps.py`, `python run.py map <project>`. `map --get` fetches the files once into the cache on D (about 100 MB), with a short list of where they
    came from. Cliopatria is cut into one small file per state, so 177 MB is read only once.
14. **`maps.json`**, one map per place in the video: the part of the world, the year or years, and what is on it: `area` (a state in a year), `place`,
    `route`, `label`. **Each has `source`:** `cliopatria:<Name>:<FromYear>`, `naturalearth:...`, or a web page with the sentence. A thing without a
    source stops the map with its name. A route also needs its stops named by that page, and is drawn as a dashed line from stop to stop.
15. **Years:** the shape that holds that year; none there: the nearest within 25 years, and the card says "about 1529". Further away: no border, only
    places.
16. **Today's borders are not drawn on a map of the past.** Only coasts, rivers and the old state. When he talks about today, the countries come from
    the `_ind` file, always. A test holds the seven points above.
17. Drawing: Python turns the shapes into flat outlines for that part of the world (numpy, one projection that keeps the shape right in the middle),
    thins them, and writes them into the page. The page moves the camera and lets the area grow from year to year. Full screen, opaque, on V2 like a
    clip. Small text: "Borders: Cliopatria, about 1450".
18. The storyboard shows the map's picture, its sources and the word "about". The critic gets the same list and looks for a wrong name or place.
19. **The trial:** a story from the Mahabharata, 3 to 5 minutes, told respectfully and only what the epic says, in his copied voice (his wish, 26 Dec 2026; the tool is on
    his computer, never in the repo), from start to end; saved as a video for him. Only the trial, no video of his is changed.

**Done when:** a map grows over at least four years of one state, one border without a source is refused in a test, and the trial is saved.

**Settings:** `"voice_only": "auto"`, `"history_first": true`, `"maps": true`. Switching one off gives today's way.

## Tests
- New: `tests/test_voice_only.py`, `tests/test_oldsources.py` (answers saved as small made-up files, no internet), `tests/test_maps.py`;
  `test_graphics.py` for the two new kinds.
- Must be held: a face project's plan and files are the same as before; no hole over 0.3 s; a source is a must; the seven points of India; a year
  without a shape; BCE years; the credit is in the posting text.
- Made-up examples only (a Ramayan scene: "Ram's way from Ayodhya to Lanka" is the test for a route **without** a source, which must be refused).
- The check on real files: the trial in phase 4, on a new project.

## Docs to update
`README.md` (one short part), `docs/usage.md`, `docs/user-guide.md`, `docs/research.md` (the tables above), `docs/architecture.md`, `docs/test.md`,
`docs/knowledge/genres.md`, the playbook's documentary part, the skills `edit-video`, `full-edit`, `broll`, `polish`, the planner, the reader, the
asset judge and the critic, `CHANGELOG.md`, `CLAUDE.md`.

## Cost and risk
- **Size:** the largest of EK-032 to EK-035. Four windows. Each phase is useful alone, so it can stop after any of them.
- **Claude usage:** more than a film review of the same length: about 10 pictures a minute must be chosen and looked at.
- **Downloads:** about 100 MB of maps, once; pictures are small. Nothing for the graphics card.
- **Risks:** the carrier picture may meet a step that expects a face (the test in step 2 finds it). Old pictures of the wrong time or person (the year
  on the storyboard). A border that a viewer disputes ("about", the source, his look). Few old pictures for a small topic (red cards, he gives a
  link).
- **What code cannot do:** it cannot judge whether the history told is right.

## Changes while building
- **The maps are drawn in Python, not in a browser page.** Up to 100,000 points for ten seconds of picture: drawn once, larger than the frame, then only moved and
  blended: 0.02 to 0.05 s a frame at 1080p, and no Node.js needed.
- **One packed file (45 MB) read in place,** not one small file for each state. The ground's coarse land file (50m) isn't needed.
- **Old borders: Cliopatria v0.2.2** (CC BY 4.0; 13,246 shapes of 1,644 states, to 2024): https://github.com/Seshat-Global-History-Databank/cliopatria,
  https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11822181/, https://zenodo.org/records/13363121. Its edges are rough at the coast: cut at Natural Earth's coast.
- **From 1947 on no border of that file** (it would draw today's disputes as they are held); a map of today comes from Natural Earth's file for India's point of view only:
  https://www.naturalearthdata.com/about/disputed-boundaries-policy/, https://spatialthoughts.com/2025/10/13/world-map-qgis/.
- **maps.json is written by Claude in the main window before the planner,** not by the planner: a map needs web pages opened and pictures looked at.
- **A year is never given to a legend.** "Janapada of Kuru" is in the borders file (600 to 405 BC), but when the war was is disputed: the trial uses today's map.
- **The law behind the outline:** publishing a map of India that doesn't match the Survey of India's: up to six months or a fine (Criminal Law Amendment Act 1961, section 2,
  as changed in 1990): https://www.mahapolice.gov.in/uploads/acts_rules/TheCriminalLawAmendmentAct,1961.pdf,
  https://www.mondaq.com/india/publishing/812872/maps-in-publications-permissions-restrictions-and-legal-consequences. No official outline as a file for programs
  was found, so his one look stays.
- **Museums (26 Dec 2026):** The Met's search is `/v1.1/search` now; the Rijksmuseum needs no key since 2025 (data.rijksmuseum.nl); Wikimedia Commons gives only certain
  widths (1280, 1920, 3840). The search takes small copies; only the chosen picture is fetched big.
- **A map too short for its years** is told at `broll --check` (seen in the trial: 4 seconds for 3 years).
