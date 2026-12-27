#!/usr/bin/env python3
"""Voxel lyric reel renderer.

Usage:
  python3 render.py SONG CONFIG.json OUT.mp4            # full render
  python3 render.py SONG CONFIG.json preview_dir --preview   # one still per scene

CONFIG.json:
  {"duration": 37.37, "song_start": 0,
   "scenes": [{"set": "room", "start": 0,
               "words": [["Kaho",0.0],["main",0.38],["kya",1.12,1]]}, ...]}
  - set: room | park | road | rain | river | window | bridge | sunrise
  - words: [text, seconds-from-song_start] ; third element 1 = highlight (pink)
  - scene start = first word time of that line (or a little before)

Needs: node, ffmpeg, puppeteer-core, a Chromium. Auto-detected in common
places; override with env PUPPETEER_CORE and CHROME_BIN.
"""
import glob, json, os, shutil, subprocess, sys, tempfile

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(SKILL, "assets")

def find_puppeteer():
    if os.environ.get("PUPPETEER_CORE"):
        return os.environ["PUPPETEER_CORE"]
    cands = glob.glob(os.path.expanduser("~/workspace/tools/*/node_modules/puppeteer-core")) + \
            glob.glob(os.path.expanduser("~/node_modules/puppeteer-core"))
    return cands[0] if cands else "puppeteer-core"

def find_chrome():
    if os.environ.get("CHROME_BIN"):
        return os.environ["CHROME_BIN"]
    cands = sorted(glob.glob(os.path.expanduser(
        "~/.cache/ms-playwright/chromium-*/chrome-linux/chrome")))
    for name in ("chromium", "chromium-browser", "google-chrome", "chrome"):
        p = shutil.which(name)
        if p:
            cands.append(p)
    return cands[0] if cands else None

def main():
    args = [a for a in sys.argv[1:] if a != "--preview"]
    preview = "--preview" in sys.argv
    if len(args) != 3:
        print(__doc__); sys.exit(2)
    song, cfg_path, out = args
    cfg = json.load(open(cfg_path))
    dur = float(cfg["duration"]); song_start = float(cfg.get("song_start", 0))
    scenes = cfg["scenes"]
    assert scenes and scenes[0]["start"] == 0, "first scene start must be 0"
    stills = [min(dur - 0.2, s["start"] + 1.4) for s in scenes]

    work = tempfile.mkdtemp(prefix="voxel-reel-")
    for f in ("index.html", "capture.js", "three.module.min.js", "Baloo2-ExtraBold.ttf"):
        shutil.copy(os.path.join(ASSETS, f), work)
    json.dump(cfg, open(os.path.join(work, "config.json"), "w"))
    env = dict(os.environ, PUPPETEER_CORE=find_puppeteer())
    chrome = find_chrome()
    if chrome:
        env["CHROME_BIN"] = chrome
    mode = "stills" if preview else "frames"
    subprocess.run(["node", os.path.join(work, "capture.js"), work, mode, work,
                    str(dur), ",".join(f"{t:.2f}" for t in stills)],
                   check=True, env=env)
    if preview:
        os.makedirs(out, exist_ok=True)
        for i in range(len(scenes)):
            shutil.copy(os.path.join(work, f"still{i+1}.png"),
                        os.path.join(out, f"still{i+1}.png"))
        print("preview stills in", out)
        return
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30",
                    "-i", os.path.join(work, "frames", "f%05d.jpg"),
                    "-ss", str(song_start), "-t", str(dur), "-i", song,
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out],
                   check=True)
    print("done", out)

if __name__ == "__main__":
    main()
