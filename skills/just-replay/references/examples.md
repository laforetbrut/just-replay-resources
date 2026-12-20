# Complete examples

Six films and pictures, from the simplest to the richest. Each one gives the goal, the calls in order with their
arguments (JSON), the checks to run before the export and the result to expect. Numbers are examples: take positions
from the replay (`get_entity`, `ground_height`), ticks from its length (`get_state`) and names from `list_files`,
`list_emotes` and the answers of the tools. `T` is the first tick of the scene. Ticks are 20 a second.

Rules that hold in every example (details in `SKILL.md`, "Quality rules"):

- Look at pictures before you export: `render_frames` at the start, middle and end of each shot.
- `check_camera_path` and `check_film` must come back clean, or you can say what is left and why.
- Export a draft at `HD_720` first when the film is longer than 10 seconds, then the real one.
- Ready emotes (`af_*`) must be copied into `justreplay/emotes/` first: `emotes.md`.

## 1. A shot around the player, with a title

**Goal:** 6 seconds (120 ticks), the camera turns around the player who recorded, a title fades in and out. One MP4,
1080p, 30 fps.

1. `get_state {}`; a replay open? Else `list_replays {"query": "..."}` and `open_replay {"replay": "<id>"}`.
2. New projects hide the recording player. Show it: `set_editor_view {"projectHidesRecorder": false}`.
3. Pick `T`: a marker (`list_markers {}`) or a still moment. `get_entity_track {"id": "recorder", "from": T,
   "to": T+120}`: read `distance`. About 2 blocks or less: a fixed orbit works. More: use the FOLLOW camera of step 4b.
4. The subject point is the eyes, feet plus 1.5: `get_entity {"id": "recorder", "tick": T}` gives the feet.
   a. Fixed: `camera_preset {"preset": "ORBIT", "subject": [10.5, 65.5, -3.2], "tick": T, "duration": 120,
      "degrees": 140, "radius": 5, "height": 1.2}`.
   b. Walking player: `edit_camera {"action": "add", "type": "FOLLOW", "name": "Orbit", "target": "recorder",
      "followMode": "ORBIT", "orbitSpeed": 42, "distance": 5, "height": 0.8, "smoothing": 0.3}` (42 degrees a second,
      about 140 over the shot), then `edit_cut {"action": "add", "tick": T, "camera": "Orbit"}`.
5. `check_camera_path {"camera": "project", "from": T, "to": T+120}`. Spans? `undo {}` and raise `height`, widen
   `radius` or turn fewer `degrees`; check again until `clear` is true.
6. Title: `edit_overlay {"action": "add", "type": "TEXT", "anchor": "SCREEN", "text": "THE LONG WALK",
   "screenX": 0.5, "screenY": 0.84, "pivot": "CENTER", "screenSize": 0.07, "start": T+12, "end": T+108,
   "fadeIn": 12, "fadeOut": 12, "inAnim": "FADE", "outAnim": "FADE", "glow": true}`. The title sits in the lower
   fifth of the picture, inside the safe area.
7. Fades: `set_effects {"fadeIn": 8, "fadeOut": 12}`.
8. Checks: `check_film {}`; `render_frames {"ticks": [T+2, T+60, T+118], "width": 640}`. Look at all three: the player
   is in frame and not smaller than a fifth of the height, the title is readable on the first and last.
   `render_frames {"ticks": [T+60], "effects": "none"}` shows the same frame sharp when the grade softens it.
9. `start_export {"from": T, "to": T+120, "name": "long_walk_draft", "resolution": "HD_720", "fps": 30}` for a draft,
   then the same with `"resolution": "FULL_HD_1080"`. `get_export {"wait": true}` until `done` is true; `list_exports
   {}` gives the file and size.

**Expected:** a 6 second MP4 (1920x1080, 30 fps), the camera turning about 140 degrees around the player at a steady
distance, never inside a block, the title fading in at 0.6 s and out at 5.4 s.

## 2. Two people talking: shot, reverse shot, voices and subtitles

**Goal:** a 14 second dialogue between Alex and Steve. Wide, then a close shot of whoever speaks, back to the wide
one. Spoken lines (if a voice service is set up) and subtitles burned in. Exports as 16:9.

Lines: Alex "Did you see that?" (T+20 to T+80), Steve "I saw nothing." (T+90 to T+150), Alex "Then why is the door open?"
(T+160 to T+250). The scene ends at T+280.

1. `scene_state {}` for the place, `list_files {"kind": "skins"}` for two different skins, and for voices
   `list_media_services {}`.
2. Copy `af_talk_a.json`, `af_talk_l.json`, `af_listen.json`, `af_listen_r.json`, `af_idle.json` into
   `justreplay/emotes/` and check `list_emotes {}` shows them.
3. One `batch` with `"state": true` (no `y`: the feet go on the ground; yaw 0 looks south, so the one in the north looks
   south):
   `batch {"calls": [
     {"tool": "edit_actor", "arguments": {"action": "add", "name": "Alex", "skin": "alex.png", "x": 20.5, "z": 3.5, "yaw": 0, "tick": T}},
     {"tool": "edit_actor", "arguments": {"action": "add", "name": "Steve", "skin": "steve.png", "x": 20.5, "z": 6.5, "yaw": 180, "tick": T}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Alex", "tick": T, "type": "CUSTOM_EMOTE", "param": "af_idle", "duration": 20}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Alex", "tick": T+20, "type": "CUSTOM_EMOTE", "param": "af_talk_a", "duration": 60}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Steve", "tick": T+20, "type": "CUSTOM_EMOTE", "param": "af_listen", "duration": 70}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Steve", "tick": T+90, "type": "CUSTOM_EMOTE", "param": "af_talk_l", "duration": 60}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Alex", "tick": T+90, "type": "CUSTOM_EMOTE", "param": "af_listen_r", "duration": 70}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Alex", "tick": T+160, "type": "CUSTOM_EMOTE", "param": "af_talk_a|1.2", "duration": 90}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Steve", "tick": T+160, "type": "CUSTOM_EMOTE", "param": "af_listen", "duration": 120}}],
    "state": true}`.
   Read `state`: both `onScreen`, `feet` on the ground, no `keyIssues`, `problems` empty. The two stand 3 blocks apart:
   close enough to talk, far enough not to touch.
4. Subtitles, burned in and kept inside the safe area:
   `edit_subtitle {"action": "options", "burnIn": true, "safeArea": true, "srt": true}`, then one call per line, for
   example `edit_subtitle {"action": "add", "text": "Did you see that?", "start": T+20, "end": T+80, "background": true}`.
   A subtitle lasts at least 1.5 s and shows its whole text for its reading time (about 15 characters a second).
5. Voices (only when asked: each line costs credits): `edit_audio_track {"action": "add", "name": "Voices",
   "voice": true}`, then `generate_media {"service": "<name>", "kind": "VOICE", "prompt": "Did you see that?",
   "start": T+20, "actor": "Alex", "track": "Voices"}` for each line, and `set_audio_mix {"duckMusic": true}`. The
   answer gives the clip's length: it must end before the next line starts; if not, shorten the text or move the
   next line, never speed the clip past 1.15x. The actor talks while its clip plays (`talkMotion`).
6. Cameras: `standard_shots {"subjects": ["Alex", "Steve"], "from": T, "to": T+280, "shots": ["two_shot", "single_a",
   "single_b", "single_a", "two_shot"], "focus": true}` places every camera on one side of the line between them (the
   180 degree rule) and cuts the range into five equal shots. If it refuses a camera used twice, call it twice, over
   two stretches. Read the answer: `crossings` must be empty, and each camera names its subject.
7. Retime the cuts to the lines: `timeline_tracks {"groups": ["shots"]}` for the shot ids, then `timeline_edit
   {"action": "set_range", "id": "<shot>", "start": ..., "end": ...}` so that: wide T to T+20, Alex T+20 to T+85,
   Steve T+85 to T+155, Alex T+155 to T+255, wide T+255 to T+280. Each cut falls about 5 ticks after the end of a line.
   Ranges follow each other with no gap and no overlap.
8. Checks: `check_film {}` (same skin, overlap, something in a head, a camera in a block). `contact_sheet {}` shows
   start, middle and end of every shot at once: each close shot shows the speaker, not the listener. If an arm crosses
   the head, change that emote (see `emotes.md`, known problem).
9. `render_preview {}`, `get_sequence {}` until done, then `export_film {"name": "door", "resolution": "FULL_HD_1080",
   "fps": 30, "loudness": -14}`, `get_sequence {}` until done. If `soundMissing` is true, read `warnings`.

**Expected:** a 14 second 16:9 film; the camera is on Alex while Alex speaks, on Steve while Steve speaks, the cut is
just after the line; the subtitles stay on screen for their line and nothing else; sound -14 LUFS.

## 3. An action scene: a fight, slow motion and bullet time

**Goal:** about 14 seconds with the slow motion. A knight strikes, the raider dodges, the second blow lands, slow motion on the hit, one second of
bullet time, a shockwave. Three cameras. 16:9, 60 fps.

Timeline from `T`: guard 0 to 56; first slash 58; dodge 56 to 100; uppercut 100; the hit lands at 108; slow motion
92 to 140; bullet time at 106; end at 180 (9 seconds at normal speed).

1. Copy `af_box_guard.json`, `af_slash.json`, `af_matrix_dodge.json`, `af_uppercut.json`, `af_fall_back_ko.json`.
   Check with `list_emotes {}`.
2. Two actors 3 blocks apart, facing each other, the knight with a sword (a fight at 3 blocks keeps the two bodies
   apart, which `check_film` checks as `overlap`):
   `batch {"calls": [
     {"tool": "edit_actor", "arguments": {"action": "add", "name": "Knight", "skin": "knight.png", "x": 30.5, "z": 10.5, "yaw": 0, "mainHand": "minecraft:iron_sword", "tick": T}},
     {"tool": "edit_actor", "arguments": {"action": "add", "name": "Raider", "skin": "raider.png", "x": 30.5, "z": 13.5, "yaw": 180, "tick": T}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Knight", "tick": T, "type": "CUSTOM_EMOTE", "param": "af_box_guard", "duration": 58}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Raider", "tick": T, "type": "CUSTOM_EMOTE", "param": "af_box_guard", "duration": 56}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Knight", "tick": T+58, "type": "CUSTOM_EMOTE", "param": "af_slash", "duration": 40}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Raider", "tick": T+56, "type": "CUSTOM_EMOTE", "param": "af_matrix_dodge", "duration": 44}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Knight", "tick": T+100, "type": "CUSTOM_EMOTE", "param": "af_uppercut", "duration": 80}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Raider", "tick": T+104, "type": "HURT", "duration": 10}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Raider", "tick": T+108, "type": "CUSTOM_EMOTE", "param": "af_fall_back_ko", "duration": 72}}],
    "state": true}`.
   Slash and uppercut are blows in the air: they do not reach 3 blocks. Close the distance for the second blow with
   `edit_actor_keyframe {"action": "add", "actor": "Knight", "tick": T+96, "z": 11.8}` (the knight steps in just before
   the uppercut), after the same call at `T+88` with `"z": 10.5` so he stays put until then. `fall_back_ko` lies the raider on his back: render a frame at T+170 and lower the actor with a
   keyframe if he floats.
4. Sound: `edit_audio_clip {"action": "add", "file": "sound:minecraft:entity.player.attack.sweep", "start": T+62,
   "anchor": "ENTITY", "entity": "actor:<knight id>"}` and the same with `sound:minecraft:entity.player.attack.crit`
   at T+108 on the raider.
5. Cameras (a camera never inside an actor: `check_film` says `camera_in_entity`):
   - Wide: `edit_camera {"action": "add", "type": "STATIC", "name": "Wide", "x": 36, "y": 66.2, "z": 12, "yaw": 90,
     "pitch": 6, "fov": 60}`.
   - Side follow with a handheld feel: `edit_camera {"action": "add", "type": "FOLLOW", "name": "Side", "target":
     "actor:<knight id>", "followMode": "SIDE", "distance": 4, "height": 0.4, "smoothing": 0.4, "handheld": "running"}`.
   - Impact, aimed at the raider: `edit_camera {"action": "add", "type": "STATIC", "name": "Impact", "x": 33, "y": 65.6,
     "z": 11.5, "yaw": 100, "pitch": 4, "fov": 50, "lookAt": "actor:<raider id>"}`.
   Cuts: `edit_cut {"action": "add", "tick": T, "camera": "Wide"}`, `{"tick": T+56, "camera": "Side"}`, `{"tick":
   T+100, "camera": "Impact"}`, `{"tick": T+140, "camera": "Wide", "transition": "DISSOLVE", "transitionTicks": 10}`
   (all `edit_cut {"action": "add", ...}`; no blend on a hard cut), then `edit_cut {"action": "end", "tick": T+180}`.
6. Slow motion around the hit (speed keys: 0.1 to 8, a `ramp` key changes smoothly to the next one):
   `edit_speed {"action": "set_key", "tick": T+92, "speed": 1, "ramp": true}`, `{"tick": T+100, "speed": 0.25}`,
   `{"tick": T+124, "speed": 0.25, "ramp": true}`, `{"tick": T+140, "speed": 1}` (each one a `set_key`). Keep the
   game sounds from dropping too low: `edit_speed {"action": "set_sounds", "soundMin": 0.6, "soundMax": 1.2}`.
7. Bullet time on the hit: `edit_speed {"action": "add_freeze", "tick": T+106, "seconds": 1, "orbit": 150, "push":
   1}` stops the picture for a second while the live camera (Impact) turns 150 degrees around the raider and moves a
   block toward him.
8. Effects: `edit_scene_fx {"action": "add", "type": "SHOCKWAVE", "x": 30.5, "y": 65, "z": 13, "start": T+108,
   "end": T+130}`; `edit_scene_fx {"action": "add", "type": "PARTICLES", "particle": "minecraft:crit", "shape":
   "SPHERE", "x": 30.5, "y": 66.5, "z": 13, "start": T+108, "end": T+122, "values": {"rate": 30, "radius": 0.3,
   "lifetime": 12, "size": 0.4, "max_screen": 5}}` (`max_screen` keeps a close particle under 5 % of the frame
   height); `edit_effect {"action": "add", "type": "FLASH", "tick": T+108}`.
9. Checks: `check_camera_path {"camera": "project"}`; `check_film {}`; `render_frames {"ticks": [T+30, T+80, T+106,
   T+112, T+170], "effects": "none"}`. Particles are drawn only while the replay plays: judge them on
   `render_preview {}` or the export, not on paused frames. Look for the sword crossing a head or the knight inside
   the raider.
10. `start_export {"name": "duel", "resolution": "FULL_HD_1080", "fps": 60, "motionBlur": 0.4, "blurSamples": 4}`
    (the cut track is the range). A draft first at `HD_720`, 30 fps.

**Expected:** a film of about 14 seconds once slow motion and the freeze are counted: guard, a slash that misses, a dodge, the
uppercut at slow speed, a one second turn around the impact with a shockwave and a flash, the raider on the ground.

## 4. A posed photo

**Goal:** a picture of one character in a hero pose, on a gradient background, with studio lights. PNG, 16:9 (use
`SQUARE` or `FOUR_FIVE` for a social post).

1. Copy `af_pose_hero.json` (a hold of 40 ticks).
2. An actor on the ground, posed: `edit_actor {"action": "add", "name": "Mira", "skin": "mira.png", "x": 12.5, "z": 4.5,
   "yaw": 180, "tick": T}`; its answer gives the id. `edit_actor_action {"action": "add", "actor": "Mira", "tick":
   T, "type": "CUSTOM_EMOTE", "param": "af_pose_hero", "duration": 120}`. The pose is complete at T+40: the photo is
   taken at `T+60`.
3. `get_photo {}` lists the subjects to choose from (`actor:<id>`, or the UUID of a recorded player; never `recorder`).
4. `photo_setup {"subjects": ["actor:<id>"], "onlySubjects": true, "tick": T+60, "frame": true, "format": "LANDSCAPE",
   "background": "GRADIENT", "color": "#1b2a49", "color2": "#6c8ebf", "gradientAngle": 90, "lights": "THREE_POINT",
   "lightIntensity": 1, "groundShadow": true, "shadowOpacity": 0.5, "grade": "CINEMATIC", "output": "PNG"}`.
   `frame: true` puts the camera in front of the subject; `orbitYaw` and `dolly` then move it around.
5. `photo_render {"name": "mira_hero"}`, then `get_photo {}` until the file is written, and open the picture. The
   character is whole in frame with space around the head, and in the hero pose, not at rest. If it stands at rest,
   the emote did not reach the photo: pose the actor with `apply_pose` (`list_animations` lists the poses) at that
   tick instead.
6. Keep the look: `save_photo_preset {"name": "hero studio"}`; the next photo is `apply_photo_preset` and a new
   subject.

**Expected:** a PNG at the size of the format (1280x720 for the thumbnail format, 1920x1080 for `LANDSCAPE` at scale
1), the character lit from three sides on a blue gradient with a soft shadow, nothing else of the world.

## 5. A music clip

**Goal:** 20 seconds cut to a track: two dancers, a camera change every four beats, slow motion on the drop and a
title on the last bar. 16:9, 60 fps, sound at -14 LUFS.

1. `list_files {"kind": "audio"}` gives the track (the person puts it in `justreplay/audio/`).
   `edit_audio_track {"action": "add", "name": "Music"}`, then `edit_audio_clip {"action": "add", "file": "theme.ogg",
   "track": "Music", "start": T, "fadeOut": 40}`, then `detect_beats {"clip": "<clip id>"}`: note `bpm`, the beat
   ticks (`beats`) and the bars (`downbeats`). A beat is `1200 / bpm` ticks long: 120 bpm gives 10 ticks.
2. Game sounds under the music: `set_audio_mix {"gameVolume": 0.15, "loudness": -14}`.
3. Dancers: two actors as in example 2, then a loop on each, sped up so one cycle fits a beat. `af_disco_point` lasts
   16 ticks; at 120 bpm, speed = 16 / 10 = 1.6: `edit_actor_action {"action": "add", "actor": "Mira", "tick": T,
   "type": "CUSTOM_EMOTE", "param": "af_disco_point|1.6", "duration": 400}` and `af_jump_joy` (14 ticks, `|1.4`) on
   the second. Change emotes on a downbeat with the next action.
4. Cameras, each one over the whole range so a cut to it shows another part of its move: `camera_preset {"preset":
   "ORBIT", "subject": [..eyes..], "tick": T, "duration": 400, "degrees": 360, "radius": 5, "height": 1}`, then
   `CRANE` (`height` 5), `TRAVELLING` (`distance` 8) and `DOLLY_ZOOM` on the same subject; each call names its camera.
5. Cut on the beat: `cut_on_beats {"cameras": ["<orbit>", "<crane>", "<travelling>", "<dolly>"], "from": T, "to":
   T+400, "every": 4, "blend": 0, "transitionPreset": "cut"}`: first beat on the first camera, a cut every four
   beats. Close the cut track with `edit_cut {"action": "end", "tick": T+400}` and check the cut ticks in `get_project
   {"sections": ["cuts"]}`: they sit on beats.
6. The drop (the downbeat after the build, say tick D): slow motion that comes back on the beat: `edit_speed
   {"action": "slowmo_on_beat", "from": D, "to": D+80, "speed": 0.4, "toSpeed": 1, "every": 4, "lead": 8}`. Cut to a
   close camera at D.
7. Title on the last bar: `edit_scene_fx {"action": "add", "type": "PARTICLE_TEXT", "text": "NIGHT SHIFT",
   "particle": "minecraft:end_rod", "x": 12, "y": 68, "z": 4, "start": T+320, "end": T+400, "values": {"scale": 0.12}}`
   (sharp text, readable on a paused frame), or `edit_overlay` for a flat title. `set_effects {"fadeIn": 10,
   "fadeOut": 40}`.
8. Checks: `check_camera_path {"camera": "project"}` (every camera is live, so every path counts), `check_film {}`,
   `contact_sheet {}`, `render_preview {}`. In the preview, cuts land on the kick, never between two beats.
9. `start_export {"name": "night_shift", "resolution": "FULL_HD_1080", "fps": 60, "loudness": -14}`.

**Expected:** a 20 second clip, a cut every four beats, a short slow motion at the drop that snaps back on the beat, the
title on the last bar, fades at both ends.

## 6. A vertical thumbnail

**Goal:** a 9:16 picture (1080x1920) of a character with a title, for a phone cover or a story. A PNG.

1. An actor in a still pose as in example 4: `af_pose_peace` or `af_pose_up`, photo tick `P`.
2. A camera for it: `edit_camera {"action": "add", "type": "STATIC", "name": "Cover", "x": 12.5, "y": 66.3, "z": 8.5,
   "yaw": 0, "pitch": 4, "fov": 45}`, `edit_cut {"action": "add", "tick": P, "camera": "Cover"}`. Aim from a distance of
   3 to 4 blocks with a narrow field of view: a vertical frame cuts the sides, so the subject stays tall.
3. Vertical framing from the 16:9 master: `set_framing {"aspect": "VERTICAL", "follow": "actor:<id>"}` keeps the actor
   inside the 9:16 window.
4. Title, in the lower part but above the 20 % the phone apps cover: `edit_overlay {"action": "add", "type": "TEXT",
   "anchor": "SCREEN", "text": "FIRST NIGHT", "screenX": 0.5, "screenY": 0.72, "pivot": "CENTER", "screenSize": 0.06,
   "start": P-1, "end": P+2, "glow": true}`.
5. Check at the real size: `render_export_frame {"tick": P, "aspect": "VERTICAL", "resolution": "FULL_HD_1080"}` draws
   the 1080x1920 frame into the export folder and returns a small copy. The character is whole, the head sits in the
   upper third, the title is clear of the top 15 % and bottom 20 %.
6. `start_export {"from": P, "to": P+1, "aspect": "VERTICAL", "resolution": "FULL_HD_1080", "format": "png",
   "name": "cover"}`; `get_export {"wait": true}`, then `list_exports {}` for the file.
   A transparent version: `"transparent": true` (RGBA, only the entities stay).

**Expected:** one 1080x1920 PNG with the character centred and the title below it, nothing in the phone's button zones.

## What to do when a check fails

| Symptom | Fix |
|---|---|
| `check_camera_path` returns spans | `undo {}`, raise `height`, widen `radius`, move the keyframe; check again |
| `camera_in_block` or `camera_in_entity` in `check_film` | move that camera (a static one: its `x, y, z`; a path: its keyframes), never the actors to suit it |
| `same_skin` | give the second actor another `skin` |
| `overlap` or `in_head` | move one actor, or change an emote (`emotes.md`, known problem) |
| Subject hidden behind blocks | another side of the line (`side` of `standard_shots`), or a higher camera |
| `render_frames` shows missing terrain | more `warmup` (a big camera jump), not a new camera |
| A line ends after the next cut | shorten the text or move the cut; never speed a voice clip past 1.15x |
