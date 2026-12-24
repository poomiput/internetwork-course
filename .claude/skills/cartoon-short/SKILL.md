---
name: cartoon-short
description: Make a vertical 1080x1920 Thai comedy 3D cartoon short (blocky original characters, AI Thai voice-over, subtitles, synthesized music and effects) as an MP4. Use when asked for a การ์ตูนสั้น, คลิปตลก, มีมการ์ตูน, a new episode with บอม, or edits to an earlier one.
---

# Cartoon short

One command turns a story into an MP4. Needs a container with ffmpeg, python3, node and Playwright's Chromium; Three.js, edge-tts and numpy install themselves into the work folder. No GPU needed.

```bash
K=.claude/skills/cartoon-short; W=<scratch folder>
PREVIEW=1 $K/scripts/make.sh <story> $W     # one still per shot -> $W/preview.jpg, LOOK at it
$K/scripts/make.sh <story> $W out.mp4       # full render, run in background (~5 min per minute of video)
```

`stories/paepnueng.*` is a complete working example. Copy it for a new story.

## Workflow

1. **Story first.** Offer 2-3 ideas about things most people do, or use the topic given. If asked to look online, search for what people complain about, take the situation only, and write new jokes.
2. Write `stories/<name>.json` and `stories/<name>.js`.
3. Preview, fix framing, preview again. Check key moments with `node scripts/render.cjs $W at 3.2,10.5`.
4. Render in background, look at `$W/check.jpg`, send the MP4.
5. Sound cannot be heard here: say so and ask the user to listen.

Always original characters, stories, music and mini-games. Never draw or retell existing films, games or other creators' clips.

## What makes it funny

- 45-60 s, 12-20 shots, a new shot every 2-4 s. Lines under about 8 words.
- Pattern: hook, claim vs reality 3 times and escalating, long silence, twist, second twist.
- Open mid-action: the first 3 s should show something odd that raises a question (loud sound, then silence, then a small sound), and explain it afterwards.
- Narrator deadpans the truth right after the lie. Hold 0.8-1.2 s after each punchline (`post`).
- Casual friend speech (มึง/กู) inside the cartoon is fine; save strong words for one peak.

## story.json

- `title`: shown during shot 1. `sets`: any of `street bedroom bathroom living kitchen classroom field beach foodstall neighbors mookata clinic ride exam ui trip kit noodle condo yard ghost salon gym dorm cafe office` (`ride` needs `neighbors` before it; `exam` needs `neighbors` and `classroom`; `trip` needs `ui neighbors beach ride` before it; the newer sets list what they need in their first line; load `ui`, then `neighbors`, then places, then `kit`).
- `shots`: `[name, pre_seconds, speaker, text, post_seconds, {rate,pitch}?]`. Empty text = silent shot of pre+post seconds.
- Speakers: `n` narrator, `m` the narrator character speaking on screen, `b` Bom, `d` high voice, `g` Bom's girlfriend Mint. Override in `voices`.
- `share` (required, the user wants it on every clip): `แชร์ไปให้เพื่อนที่...` finished to fit the joke, `\n` to break the line. It pops up at the top 0.5 s after the last line, so give the last shot a `post` of 3 s or more and keep the top fifth of that frame clear.
- Optional: `share_at` (seconds into the last shot; use it to land one more gag after the line appears) and `note` (small text at the bottom of the last shot). `share` may also start `ส่งคลิปนี้ไปให้เพื่อน`.
- `quiet`: shots without the beat. `sfx`: `[type, shot, offset or "v+x" (x s after the voice), duration?]`. Types: bonk slide moo ring squawk crow tick run game splash rain wind sad zap sizzle oink siren engine thud tink snore scribble tada sea bark pop shutter slurp ding knock snip ghost fan cash boing outro.

## story.js

Must define `STORY`: one function per shot name, each returning its scene, plus optional `reset(c)` run every frame first (hide props there).

- `c`: `t` global time, `u` time in shot, `v` time since voice started, `d` voice length, `after` time since it ended, `k` 0-1 progress, `sp` speaking 0/1, `op` mouth opening, `bk` blink.
- Actors: `n` (teal hoodie, headband), `b` = Bom (yellow spikes, orange shirt). Parts: `r` root, `hip`, `hd`, `L/R.{a,e,h}` arm, elbow, hand, `ll/lr` legs.
- Arms: `J(p, L, R)`, each `[shoulderX, shoulderZ, elbowX, elbowZ]`. Presets `REST CROSS HIPS SHRUG PHONE`; blend with `mixP(A,B,k)`. Negative X raises forward; left Z is negative going outward, right Z positive.
- Helpers: `walk(p,t)`, `sit(p)`, `bend(p,on)` (knees bent, for chairs and kneeling; call with false in `reset`), `lie(p)`, `wind(t,amount,lean)`, `shirtless(on)`, `sun(scene,color,intensity,env)`, `ez(x)` smooth 0-1, `H(i)` stable random.
- `neighbors`: extra people `aunt`, `gramps`, `rider` (posed like `n`/`b`) and `bike`. Call `npcReset(c.t)` in `reset`, then `npcs(scene, aunt, ...)` in the shot. Props `ladle`, `cane`. They speak as `d` with their own `elv`.
- Face: `p.f.set({m:'open|flat|smirk|frown|wob', o:0-1, lid:0-1, lx, ly, br, ang, bag, soot, sp:'x|tear'})`. For talking use `m:c.sp?'open':'smirk', o:c.op`.
- Camera: `A(x,y,z, lookX,lookY,lookZ, fov)`; also sets focus. Portrait is narrow: visible width is about 0.37 x distance. Head centre is y 2.45, so one face needs z about 5.5, two people about 9.
- Scenes: `st` street, `rm` bedroom, `ba` bathroom, `lv` living room, `kt` kitchen, `cl` classroom, `fd` field, `bc` beach (`swr` swim ring, `waves`), `fs` curry stall (`stallSteam(t)`), `mk` night mookata (`pork(parent,raw)`, `panSmoke(t,k)`), `cn` clinic with `doctor`, `hw` food street (`town(distance,night)` scrolls it; `mint`, `food[0-3]`, `tbl`; call `mintReset(c.t)` in `reset`; see `ride()` in `stories/kinraidee.js` for two people on the bike), `hl` hall outside the exam room and exam desks in `cl` (`atDesk(p,x)`; teacher `kru` with `kruReset(t)` and `kruIn(scene,x,z)`; textbooks `pile`; `hold(p,sheet)` with `score('98',1,name)`; `confetti(t)`). Props: `dr` glass door, `rn` rain, `bf` buffalo, `sg` sign, `um` umbrella, `hat` chef hat, `ph`/`pb` phones. Hide `dr` and `rn` in `reset` when using the street.

- `ui` (overlays, call `uiReset()` in `reset`): `speed(t,color)` impact lines, `word(text,k,top,rot,color,size)`, `tag(name,role,color,k)` character label, `chat({title,msgs,typing,read,top,k})`, `frame(name,caption)` photo post, `hud(out,pop)` who is still in, `circle(obj,k,r)` red ring around an object, `flash`.
- `kit` (use it in every new story): `put(p,scene,x,z,ry,y)`, `say(p,c,face)` talking mouth, `cell(p,'ear'|'look')` phone, `sweat(p,t)`, `board(parent,w,h,px,py,draw,x,y,z)` drawn sign, `hide(...)`, `fresh(p,t)`, `tube(mesh,points,r)`, `mouth(p)`, `WAI`, `spot(k)`, `shades(p)`, `micOn(p)`, `pages(...)`; call `kitReset()` in `reset`.
- `noodle` stall with slurping `noodles(t,from,to)`; `condo` cut-open building `dh` and lift `lf`; `yard` window with `mom`, `pa`, `kitty`, `squat(p)`; `ghost` (`pee`, stretchy `arm2`, air conditioner `acSet`, video call `callUI`); `salon` with falling hair `spikeFall`; `gym` with `tumble`; `dorm` corridor and door; `cafe` with bush `hideIn` and mannequin `man`; `office` birthday.
- `trip`: quiet friend `ton` with a phone (`tonReset`, `tonPhone`), dog ears `dogOn(person, seconds since pop)`, shirts on sticks `stk.{n,m,t,b}` with `sticks([...],t)`, `van` and `bags` in `hw`.

## Making people watch to the end and send it

- Open on a picture that does not add up, explain it later, and end on the same picture so the clip loops.
- Put a visible countdown or rule on screen ("เหลือ 3 คน") so viewers wait for the result.
- Give each character one habit that people recognise in their own friends; label it.
- Hide one thing in plain sight from the first shot and reveal it at the very end, so people replay to check (`stories/ma.js`: Ton is in the background of nearly every scene).
- Sending the clip should itself be the joke ("you are the dog").

## Better voices (ElevenLabs)

Run `ENGINE=eleven make.sh ...`. The key comes from the environment's saved network secret for `api.elevenlabs.io` (header `xi-api-key`) or `ELEVENLABS_API_KEY`; never ask for it in chat. Default model `eleven_v4` speaks Thai (override with `ELEVEN_MODEL`).

- Per-shot options: `"el": "[deadpan]"` acting tags, `"elv": "<voice id>"` a different voice for one line, `"also": ["<voice id>"]` more people saying it together, `"fx": "phone"` phone sound. Story-wide: `eleven_voices`.
- Keep tags light: "trembling" made a line unintelligible. Check every line by transcribing it back with `/v1/speech-to-text` (`scribe_v2`, `th`).
- Lines run longer than with edge-tts, so time long gags from `c.after`, not `c.u`, and use "v+x" sfx offsets.
- `LAST=1 make.sh ...` re-renders only the last shot, when nothing before it changed.
- Mispronounced word: rewrite it ("อนันต์" never came out right), or give the spoken form in `"say"`. Send requests one at a time; parallel ones hit a 429 limit.
- Unchanged lines are reused from the work folder and cost nothing. The free plan is not for commercial use.

## Known traps

- Four renderers each draw every fourth frame, so anything a shot changes (light with `sun`, visibility, position, overlay) must be put back in `reset`, or the picture flickers.
- `visible` must be a real boolean: `0` still draws.
- Keep each line of `share` under about 24 letters, or it wraps to a third line.
- To make several stories, render one at a time: one render already uses all four cores. Write the next story meanwhile.
- Raise look-at y if the title covers hair; subtitles sit at about 75% of the height.
- Cameras placed behind a wall see only the wall: hide it for that shot.
- edge-tts is an unofficial route to Microsoft's voices and sends the script text to them. For monetized clips use Azure Speech or a recorded voice.
- Suggest an AI-content label when posting.
