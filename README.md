# muse-voxel-lyric-reel

Ek Muse skill: koi bhi song do, vertical 9:16 voxel (block-style) 3D lyric
reel ban jayegi — bade sir wale voxel ladka-ladki, har lyric line par alag
detailed scene, aur chunky Hinglish lyrics jo gaane ke saath shabd-dar-shabd
ud kar aate hain.

A Muse skill: give it any song and get a vertical 9:16 voxel 3D lyric
reel — big-head voxel characters, a different detailed scene per lyric line,
and chunky Hinglish lyrics that fly in word-by-word exactly when sung.

## Muse ke saath use karo / Use with Muse

1. Is repo ko apni Muse skills folder me rakho (ya zip download karke do).
2. Muse ko song file do aur bolo: "is skill se lyric reel bana do".
3. Muse lyrics ki word-timing nikaalega, har line ke liye scene chunege,
   preview dikhayega, phir 1080×1920 reel render karega.

Poori hidayat `SKILL.md` me hai — Muse wahi padh kar kaam karta hai.

## Haath se chalana / Run manually

Chahiye: `node`, `ffmpeg`, `puppeteer-core`, ek Chromium/Chrome.

```bash
npm i puppeteer-core   # agar pehle se nahi hai
# config.json banao (example-config.json dekho), phir:
python3 scripts/render.py song.mp3 config.json preview --preview   # stills check
python3 scripts/render.py song.mp3 config.json reel.mp4            # full render
```

`config.json` me har scene ka `set`, `start` time, aur har shabd ka time
hota hai. Khaas shabd ke aage `,1` lagane se wo gulabi rang me aata hai.

Built-in scenes: `room`, `park`, `road`, `rain`, `river`, `window`,
`bridge`, `sunrise`.

## Files

- `SKILL.md` — Muse ke liye poori hidayat
- `scripts/render.py` — renderer (preview + full)
- `assets/index.html` — Three.js scene/character/font code
- `assets/capture.js` — headless frame capture
- `assets/three.module.min.js`, `assets/Baloo2-ExtraBold.ttf` — bundled
- `example-config.json` — ek asli gaane ki config misaal
