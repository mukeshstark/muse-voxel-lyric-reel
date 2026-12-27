# muse-voxel-lyric-reel

A Muse skill that turns any song into a vertical 9:16 voxel (block-style) 3D
lyric reel — big-head voxel boy and girl characters, a different detailed
scene for every lyric line, and chunky Hinglish lyrics that fly in
word-by-word, exactly when each word is sung.

## Use with Muse

1. Place this repository in your Muse skills folder, or give Muse the zip.
2. Give Muse a song file and ask: "Make a lyric reel with this skill."
3. Muse extracts the word timing of the lyrics, chooses a scene for each
   line, checks preview stills, and renders the reel at 1080×1920.

The full instructions are in `SKILL.md` — Muse reads that file and follows it.

## Run manually

Requirements: `node`, `ffmpeg`, `puppeteer-core`, and a Chromium/Chrome.

```bash
npm i puppeteer-core   # if not already installed
# Write config.json (see example-config.json), then:
python3 scripts/render.py song.mp3 config.json preview --preview   # check stills
python3 scripts/render.py song.mp3 config.json reel.mp4            # full render
```

`config.json` holds each scene's `set`, its `start` time, and the start time
of every word. Adding `,1` after a word marks it as the highlighted key
word, shown in pink.

Built-in scenes: `room`, `park`, `road`, `rain`, `river`, `window`,
`bridge`, `sunrise`.

## Files

- `SKILL.md` — full instructions for Muse
- `scripts/render.py` — renderer (preview and full render)
- `assets/index.html` — Three.js scene, character, and font code
- `assets/capture.js` — headless frame capture
- `assets/three.module.min.js`, `assets/Baloo2-ExtraBold.ttf` — bundled assets
- `example-config.json` — a real config from an actual song, as an example
