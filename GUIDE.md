# Two styles

- **Inked comic horror (default since 2026-12-27, the user wants all videos like this):** use this for every horror story, see "Comic horror engine" below.
- **Town:** 3D comedy shorts, see `town/README.md`. Only when the user asks.

# Making an episode

Vertical 1080x1920, 30 fps, about 45 s, English narration, original horror story with a twist, inked comic style (teal and ochre), word-by-word captions. Not graphic. Never reuse known characters or real people.

`episodes/01-the-long-lady/` is the working reference. For episode NN, copy its .py files to `episodes/NN-slug/` and work there.

1. Setup: `pip install --break-system-packages cairocffi kokoro-onnx soundfile scipy opencv-python-headless`. Download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ into the episode folder (git ignores them).
2. `vo.py`: replace the list L with the new story (about 100 words, 10-12 scenes: scene id, sentence, pause). Run it; it writes vo0.wav and tl.json. If it prints `!!gaps`, or a phrase's words land in a tiny time span, fix those word times in tl.json against the voice's loudness.
3. `scenes.py`: write new scene functions with `eng.py` helpers (shape, limb, hand, face, torso, brush, hatch) and update the dict F. Use a new monster, setting and twist. Extend eng.py for new characters.
4. `audio.py`: adjust cues, which use scene ids. It writes mix.wav.
5. `python3 render.py still a.jpg T1 T2 ...` draws test frames: look at them and fix problems. Captions sit at y=1510; keep mouths and key action above y=1400.
6. `python3 render.py scene ID` for each scene (two at a time), join with ffmpeg concat `-c copy`, add mix.wav with `loudnorm=I=-14:TP=-1.2`, AAC 192k, faststart. Then re-encode to CRF 24 as `videos/NN-slug.mp4` (keep it under 50 MB).
7. Check frames across the finished file, add a row to EPISODES.md, commit and push to main.

## YouTube
The user uploads to YouTube by hand. When sending an episode, also give a ready-to-paste title in the form `Title | Scary Story #shorts` and a short English description.

## Comic horror engine (`comic/`) - the look the user prefers for horror
The user rejected blocky 3D for horror stories and asked for the look of the first video (The Long Lady): inked comic drawing. For a horror episode: write `episode.json` (lines, voice, speed, ambience, sfx, no music) and run `engine/vo.py` and `town/audio.py` for narration and sound, then write `episodes/EP/comic_scenes.py` (one function per line id, dict F) using `comic/eng.py` and `comic/common.py`. Episodes 06-08 are the reference. Characters: face() kinds kid, teen, girl, guard, driver; ghoul(); mouths flat soft worry open smile grin; void eyes; tears. Stills: `python3 render.py EP still out.jpg T1 T2`. Film: `./make.sh EP` (about 90 s) writes `videos/EP-comic.mp4`.

## Long videos
Landscape, 7-10 minutes, one a week: `long/README.md`.
