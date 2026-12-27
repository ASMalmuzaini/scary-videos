# Town engine: "I live in a town where..." 3D shorts

Original blocky characters. Never copy Roblox avatars, logos, maps or sounds, other creators' stories, or real people and brands.

## Make one
1. Setup once per session: `cd town && npm i`; `pip install --break-system-packages kokoro-onnx soundfile scipy`; download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ into `engine/`. Google Chrome and ffmpeg are needed.
2. Write `episodes/NN-slug/episode.json`. The easiest way is a Python script with the helpers in `example_episodes.py` (A = actor, K = key, S = shot, C = camera); its three episodes are the reference.
3. `cd engine && python3 vo.py NN-slug`. Check the printed word segments; `RATE?` marks a line whose captions may drift.
4. `cd ../town && node film.mjs NN-slug still T1 T2 ...` writes /tmp/st_00.jpg and so on. Draw one per shot, look at them, fix cropped or hidden things.
5. `./make.sh NN-slug` (about 3 minutes) writes `videos/NN-slug.mp4`. Look at frames of the result.

## episode.json
`title, voice, speed, mood, cast, lines, shots, sfx`
- voice: am_puck, am_michael, am_fenrir, af_heart, af_bella, bf_emma, bm_george. speed about 0.95-1.0.
- **No music**: the user asked for voice and sound effects only. Leave `music` out. (`mood` matters only with `music: true`.)
- lines: `[id, text, pause, speed?]`, 10-12 lines, about 80-100 words, 28-40 s.
- cast: name -> skin, shirt, pants, hair (short spiky bob long bun afro bald), hairColor, hat (tophat cap crown), stripe, tie, sash, badge, mustache, beard, glasses, dress, shadow, big.
- shots: `line` (index), optional `from`/`to` (0-1 part of that line), `set` (street plaza room classroom sky void), `time` (day sunset night), `cam` {p,l,p2,l2,fov,shake,lin}, actors, props, hud; for room also wall, floor, rug, poster, window; classroom: board.
- actor: who, id, x, y, z, ry, anim, face, talk, s, look (overrides cast), keys [{t,x,y,z,rx,ry,rz,s,anim,face,vis,lin}].
- anims: idle walk run dance wave cheer panic float talk point pointdown hold sad cry sit type lie sleep shadowlie jump sneeze knock crouch sneak shiver.
- faces: flat happy smile laugh sad cry worry angry shock smug bored love sleep.
- props: house tree sign label bed blanket desk laptop podium boots book bills jar plane door wall car heart bubble ball cone cyl, and `boxes` with list [x,y,z,w,h,d,color] to build anything else. Props take keys, bob, spin, shake.
- hud: text, x, y (0-1), size, color, bg, rot, t0, t1.
- sfx: [line, fraction, name]: up boing bonk clang ding pop coin heart sad sneak knock sneeze cheer gasp plane car thunder boom end.
- Captions sit at 75% of the height; keep faces and signs above that. A two-person shot needs the camera about 5-7 units away.

## Story recipe
Rule in the first sentence ("I live in a town where..."). Two quick, funny examples of the rule. A character who is the exception, or a plan. A turn. A last line that lands (funny, sweet or eerie). Every episode needs its own rule, cast, colors, sets and ending: YouTube stops paying channels whose videos look made from one template.

## Cinematic look (the user asked for this look; prefer it)
Set `cine: true` on the episode (or one shot). `example_cinematic.py` made episode 05 and is the reference. It adds filmic color, glow, fog, vignette and textures. Rendering takes about 6 minutes: run it in the foreground with a 600 s timeout, or in parts.
- sets: `lane` (wet night street with detailed houses and lamps), `den` (dark wooden room); the others work too.
- shot options: rain, mist (count), mistZ, mistColor, fogD, fogColor, amb, ambI, moon, exp, bloom, flash (0-1 time), fadeOut, lit (house windows), lamps:false, flicker (true or lamp index), lampWave {z0,z1,on} (lamps die or light up along the street), focusZ.
- lights: [{x,y,z,color,i,d,decay,flicker,follow,keys:[{t,s}]}]. Near a face keep `i` between 4 and 9, or the skin burns out.
- props: wraith, lantern, bulb, glow. Actors look toward +z; ry=3.14 turns them away.
- sound: `ambience: "rain"`; sfx zap clunk whisper steps lamps.
- `python3 stills.py EP 0.7` prints one time per shot for `film.mjs EP still`.
- Not every episode should be dark: use warm evenings, snow, neon or daylight too.

- `example_horror.py` made episodes 06-08: sets mall, desert, bath (a real opening with a second actor as the reflection) and hallway; props cabin, carb, gauge, needle; faces void, grin, crysmile, none; anims still, lean, drive, phone, brush; `cctv: "CAM 1"`; ambience hum, road, drip; sfx riser sting beat lock swoosh phone brush tick.

## Daylight cinematic, objects with faces, animals (episodes 09-13, `example_mixed.py`)
- `cine: true` with `time: "day"` or `"sunset"` on the shot gives bright cinematic light (`example_mixed.py` sets `day` by default). Without `time` a cinematic shot is night. Extra shot options: `amb`, `ambI`, `sunC`, `moon` (sun strength), `fogD`, `bg`, `vig`, `bloom`, `tall` (taller room walls).
- Any prop can have a face: `f: {face, x, y, z, s, rx}`; change it with `face` in keys, `talk: 1` moves the mouth. `wad` makes a prop waddle as if it walks.
- New props: chair couch fridge table flamp suitcase (furniture with shoes), pigeon (hat, wig, flap, peck, still), cat (tie, hat, f), vacuum, mem (glowing jar), booth, handset, water, fish, ship, slippers, bike, crib, broccoli, sandwich, croissant, feather, beam. New sets: library, flood, court. New character options: hat `police`, `pacifier`, `shades`, hair `none`.
- New sounds: waves gull horn ring ringfar coo meow gavel flutter waah patter splat fall cork vac bubbles bikebell.
- Rendering takes about 9 minutes an episode, too close to the 10-minute command limit: run the batch in the background (`setsid nohup`) and wait in steps; progress is in /tmp/prog.txt.
