---
name: voxel-lyric-reel
description: Turn any song into a vertical 9:16 voxel (block-style) 3D lyric reel — big-head voxel boy/girl characters, a different detailed scene per lyric line, chunky Hinglish lyrics that fly in word-by-word exactly when sung. Use when the user gives a song and asks for a lyric reel/video, voxel animation, or cartoon music video.
---

# Voxel Lyric Reel

Always render with `scripts/render.py`. Do not write a new renderer; only write
`config.json`. The look is fixed and approved: do not redesign characters,
font, or scenes unless the user asks.

## Ask the user for
1. Song file (mp3/wav/m4a).
2. Which part of the song (default: from start, 30–40 seconds).
3. Lyrics if they have them typed. **Never guess or invent lyrics** — if the
   user gives no lyrics, transcribe the audio and show them the words you
   heard; use only words that are clearly audible.

## Hard rules (learned from rejected versions — do not repeat)
- Lyrics in **Hinglish (Roman)** by default. Devanagari only if the user
  explicitly asks.
- Words must **fly in when sung**, never be pre-written on screen. This needs
  word-level timing from transcription (see step 2).
- **A different scene for every lyric line** (6–9 scenes). One static scene
  gently moving is a failed reel.
- Scene detailing must be strong: house/room furniture, trees, lamps, lit
  windows, string lights, flowers, ground texture, background depth.
  **No empty backgrounds.**
- Characters are the big-head voxel design in the code (pagdi boy, dupatta
  girl, colourful clothes) and must be **big in frame**, never tiny toys.
- Font: big chunky rounded Roman (Baloo 2 ExtraBold, bundled), white, with
  the one key word of each line in pink/red.
- Animation smooth with easing: walk/run limb swing, head movement, camera
  slow push/orbit per scene, particles (hearts, fireflies, rain, dust).

## Steps
1. Check tools: `node`, `ffmpeg`, `puppeteer-core`, a Chromium. render.py
   auto-detects common locations; override with env `PUPPETEER_CORE` and
   `CHROME_BIN`. Install puppeteer-core with `npm i puppeteer-core` if missing
   (it does not download a browser; point CHROME_BIN at any Chromium/Chrome).
2. **Word timing:** transcribe the chosen song part with word-level
   timestamps (e.g. Whisper with `word_timestamps=True`, or any ASR that
   gives per-word start times). Map the user's lyrics onto those times.
   If word timing is truly unavailable, spread words evenly inside each line
   and tell the user sync is approximate.
3. Split into 6–9 scenes, one per lyric line. Pick a `set` that matches the
   line's mood/story. Story arc that works: alone/sad → memory together →
   journey → longing → hope → together at the end.
4. Write `config.json` (format below; see `example-config.json`).
5. **Preview first:** `python3 scripts/render.py song.mp3 config.json preview --preview`
   Look at every still. Fix overlaps, wrong set, tiny characters before
   rendering. Show the user a still if quality is in doubt.
6. Render: `python3 scripts/render.py song.mp3 config.json reel.mp4`
   Output is 1080×1920, 30fps, song muxed. Send the MP4.

## config.json
```json
{"duration": 37.37, "song_start": 0,
 "scenes": [{"set": "room", "start": 0,
             "words": [["Kaho",0.0],["main",0.38],["kya",1.12,1],["karoon",1.82]]},
            {"set": "park", "start": 2.76,
             "words": [["Mile",2.76],["jo",5.24],["sukoon",5.68,1]]}]}
```
- `duration`: seconds of video. `song_start`: offset into the song file.
  All word/scene times are seconds from `song_start`.
- `start`: when the scene begins (first scene must be 0; usually the first
  word time of the line, or up to ~2s before it for a music intro gap).
- `words`: `[text, startSeconds]`; add `,1` for the one highlighted
  (pink) key word per line.
- `set` — the 8 built-in scenes:
  - `room` — alone in a room at night, window, moon, bed, lamp (sad/alone)
  - `park` — both on a bench, trees, flowers, hearts, butterflies (memory/love)
  - `road` — walking alone on a road at sunset, lamps, houses, birds (journey)
  - `rain` — standing in rain, lightning (longing/pain)
  - `river` — sitting by a river, boat, fireflies (waiting)
  - `window` — girl at a lit window waving, boy below (distance)
  - `bridge` — running across a bridge toward her (hope/effort)
  - `sunrise` — both together at sunrise, hearts (happy ending)
- A set can repeat if the story needs it, but prefer variety; never use one
  set for the whole song.

## If a needed scene is missing
Add a `build_<name>(i)` function in `assets/index.html` following the existing
ones: call `newScene(i, lyric, sub, skyHex, sunHex, sunIntensity, hemiIntensity)`,
build with `B(parent,w,h,d,color,x,y,z,emissive)`, `tree()`, `house()`,
`lamp()`, `cloud()`, `flowers()`, `heart()`, `stars()`, `moon()`, `ground()`,
characters via `boy()` / `girl()` with `walk(p,phase)` / `idle(p,t)`, and set
`s.anim=(u,t,ue)=>{...}` (u = scene progress 0–1, t = seconds, ue = eased u;
move the camera inside anim). Register it in `BUILDERS`. Change nothing else.
Keep detailing strong and characters big.

## Quality checklist before delivering
- [ ] Every line has its own scene; no scene is empty or flat
- [ ] Characters big, faces/clothes clearly visible
- [ ] Each word appears only when sung, flying in; key word pink
- [ ] Camera moves in every scene; movement eased, not jerky
- [ ] Preview stills checked; full video 1080×1920 with song audio
