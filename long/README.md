# Long videos (1920x1080, 7-10 minutes), one a week

L02 (`episodes/L02-nine-foot-suit`) keeps its own sets and people in `tailor.py`, and `build_ep.py` holds the script and the sound cues by word: `build_ep.py` -> `engine/vo.py` -> `build_ep.py post` (longer pauses, cue times) -> `town/audio.py`. Hands that hold things: `pinch` and `fist` in `tailor.py`. Do not reuse its story, sets or monster.

Reference: `episodes/L01-no-fourth-floor` (There Is No Fourth Floor). Look: inked comic horror, the same as episode 01. No music.

1. Setup: `pip install --break-system-packages cairocffi kokoro-onnx soundfile scipy opencv-python-headless`; put `kokoro-v1.0.onnx` and `voices-v1.0.bin` (see GUIDE.md) in `engine/`; copy `long/fonts/*.ttf` to `~/.fonts` and run `fc-cache -f` (Kalam = handwriting, Special Elite = typewriter).
2. Story: ONE original story with a slow build and a twist that sends the viewer back to the start (or several stories inside one frame story). About 1,000-1,300 words, 60-90 short lines. The first line is the hook; a new picture at least every 5-7 seconds. Every video needs its own place, monster, rule and twist: no template, no reused plot.
3. `episodes/LNN-slug/episode.json`: voice, speed .86, ambience, `quietcuts: 1`, lines `[id, text, pause, speed or null, voice]` (the last two only for another speaker: bm_lewis = deep, af_sarah = woman). Run `engine/vo.py`. Then lengthen the pauses about 1.6x (L01 did this by inserting silence in vo0.wav and shifting tl.json).
4. `long_scenes.py`: one function `s_<line id>(c,t,u,d)` per line, using `long/setl.py` (lobby, elevator, hall, hotel, board, phone, lamp, paper, book, sam, woman, bellhop, backsam in L01...) and `at(id, word)` to time things to the voice. Draw NEW sets and a NEW monster for each video.
5. sfx in episode.json: `[line index, fraction of the line, name]`; shots `[{line, set}]` with set out / room / silent for the rain level. Run `town/audio.py`.
6. `python3 render.py EP mid out.jpg [ids]` draws two labelled frames per line: look at all of them and fix problems. Then `./make.sh EP` (about 10-15 minutes; it continues where it stopped).
7. Draw a 1280x720 thumbnail with 3-4 big words and the monster, save it as `channel/thumbs/LNN-thumbnail.jpg`.

## Clips
`python3 clip.py EP ../videos/LNN-clipK.mp4 "TOP LINE 1|TOP LINE 2" "Long title" id1 id2:w ...` makes a vertical 25-45 s clip from the finished long video: a square of the picture, a hook on top, and the long title under it. Start on the strangest line, stop on a cliffhanger, never give away the twist or the last scene. Use `:w` for shots with big text or two people. Each clip of one long video uses a different part of the story. Look at frames of every clip.

