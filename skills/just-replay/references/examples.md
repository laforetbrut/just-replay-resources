# Complete examples

Nine films and pictures, from the simplest to the richest, each one played in the game with Just Replay 1.4.7 and
checked in pictures. Each gives the goal, the calls in order with their arguments (JSON), the checks to run before the
export and the result to expect. Numbers are examples: take positions from the replay (`get_entity`, `ground_height`),
ticks from its length (`get_state`) and names from `list_files`, `list_emotes` and the answers of the tools. `T` is
the first tick of the scene. Ticks are 20 a second. The coordinates are samples from one test replay: stand actors and cameras where `ground_height {"x": .., "z": ..,
"radius": 0}` (whole numbers) and `list_entities` say there is open ground. Ids: an actor is `actor:<id>`, the id comes in the answer of
`edit_actor` and in `scene_state`.

| # | Film | Tools to learn |
|---|---|---|
| 1 | A shot around the player, with a title | FOLLOW camera, title, fades |
| 2 | Two people talking | `standard_shots`, `edit_shots`, subtitles |
| 3 | A fight with slow motion | actions, speed keys, scene effects |
| 4 | A posed photo | `photo_setup`, `photo_render` |
| 5 | A music clip cut on the beat | `detect_beats`, `cut_on_beats` |
| 6 | A vertical thumbnail | `set_framing`, `render_export_frame` |
| 7 | A trailer of a build | `create_shots`, titles |
| 8 | A comic scene with expressions | `EXPRESSION`, `edit_face`, timing |
| 9 | One long shot, no cut | PATH camera on a walking actor |

Rules that hold in every example (details in `SKILL.md`, "Quality rules"):

- Look at pictures before you export: `render_frames` at the start, middle and end of each shot.
- `check_film` must come back clean, or you can say what is left and why. `check_camera_path` reads keyframes only.
- Export a draft at `HD_720` first when the film is longer than 10 seconds, then the real one.
- Ready emotes (`af_*`) must be copied into `justreplay/emotes/` first: `emotes.md`.
- Skins: `list_files {"kind": "skins"}` names what exists; the examples use `alex.png`, `steve.png`, `ari.png`,
  `kai.png`, `zuri.png`, `noor.png`.

## 1. A shot around the player, with a title

**Goal:** 6 seconds (120 ticks), the camera turns around the player who recorded, a title fades in and out. One MP4,
1080p, 30 fps.

1. `get_state {}`; a replay open? Else `list_replays {"query": "..."}` and `open_replay {"replay": "<id>"}`.
2. New projects hide the recording player, and here it is the subject. Show it: `set_editor_view
   {"projectHidesRecorder": false}`.
3. Pick `T`: a marker (`list_markers {}`) or a still moment. `get_entity_track {"id": "recorder", "from": T,
   "to": T+120}`: read `distance`. About 2 blocks or less: a fixed orbit works. More: use the FOLLOW camera of 4b.
4. The subject point is the eyes, feet plus 1.5: `get_entity {"id": "recorder", "tick": T}` gives the feet.
   a. Fixed: `camera_preset {"preset": "ORBIT", "subject": [10.5, 65.5, -3.2], "tick": T, "duration": 120,
      "degrees": 140, "radius": 5, "height": 1.2}`.
   b. Walking player: `edit_camera {"action": "add", "type": "FOLLOW", "name": "Orbit", "target": "recorder",
      "followMode": "ORBIT", "orbitSpeed": 42, "distance": 5, "height": 0.8, "smoothing": 0.3}` (42 degrees a second,
      about 140 over the shot), then `edit_cut {"action": "add", "tick": T, "camera": "Orbit"}` and `edit_cut
      {"action": "end", "tick": T+120}`: the answer says `trackEnd`, it must be T+120.
5. A FOLLOW camera has no keyframes, so `check_camera_path` answers "The project has no camera keyframes to check":
   `check_film {}` is the check (it looks at the camera in a block or in an actor all along). A preset camera (4a):
   `check_camera_path {"camera": "project", "from": T, "to": T+120}`; spans? `undo {}` and raise `height`, widen
   `radius` or turn fewer `degrees`.
6. Title: `edit_overlay {"action": "add", "type": "TEXT", "anchor": "SCREEN", "text": "THE LONG WALK", "screenX": 0.5,
   "screenY": 0.84, "pivot": "CENTER", "screenSize": 0.07, "start": T+12, "end": T+108, "fadeIn": 12, "fadeOut": 12,
   "inAnim": "FADE", "outAnim": "FADE", "glow": true}`. The title sits in the lower fifth, inside the safe area.
7. Fades: `set_effects {"fadeIn": 8, "fadeOut": 12}`.
8. Checks: `check_film {}`; `render_frames {"ticks": [T+2, T+60, T+118], "width": 640}`. Look at all three: the player
   is in frame and not smaller than a fifth of the height, the title is readable on the middle one (the first and last
   are in the fades). `effects: "none"` shows a frame without the grade.
9. `start_export {"from": T, "to": T+120, "name": "long_walk_draft", "resolution": "HD_720", "fps": 30}` for a draft,
   then the same with `"resolution": "FULL_HD_1080"`. `get_export {"wait": true}` until `done` is true. The file name
   gets the range added (`long_walk_draft_00m15s-00m21s.mp4`): `get_export` and `list_exports` give the real name.

**Expected:** a 6 second MP4 (1920x1080, 30 fps), the camera turning around the player at a steady distance, never in
a block, the title fading in at 0.6 s and out at 5.4 s.

## 2. Two people talking: shot, reverse shot, subtitles and voices

**Goal:** a 14 second dialogue between Alex and Steve. Wide, then a close shot of whoever speaks, back to the wide
one. Subtitles burned in, spoken lines when a voice service is set up. Exports as 16:9.

Lines: Alex "Did you see that?" (T+20 to T+80), Steve "I saw nothing." (T+90 to T+150), Alex "Then why is the door open?"
(T+160 to T+250). The scene ends at T+280.

1. `scene_state {}` for the place; for voices `list_media_services {}` (`"services": []` means none: subtitles only).
2. Copy `af_talk_a.json`, `af_talk_l.json`, `af_listen.json`, `af_listen_r.json`, `af_idle.json` into
   `justreplay/emotes/` and check `list_emotes {}` shows them.
3. One `batch` with `"state": true` (no `y`: the feet go on the ground; yaw 0 looks south, so the one in the north
   looks south):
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
   Read `state`: both actors on the ground, `problems` empty. They stand 3 blocks apart: close enough to talk, far
   enough not to touch. Without a camera there is no `onScreen`, that comes with step 6.
4. Subtitles, burned in and kept inside the safe area: `edit_subtitle {"action": "options", "burnIn": true,
   "safeArea": true, "srt": true}`, then one call per line, for example `edit_subtitle {"action": "add", "text": "Did you
   see that?", "start": T+20, "end": T+80, "background": true}`. A subtitle lasts at least 1.5 s and shows its whole
   text for its reading time (about 15 characters a second).
5. Voices (only when asked: each line costs credits): `edit_audio_track {"action": "add", "name": "Voices", "voice":
   true}`, then `generate_media {"service": "<name>", "kind": "VOICE", "prompt": "Did you see that?", "start": T+20,
   "actor": "Alex", "track": "Voices"}` for each line, and `set_audio_mix {"duckMusic": true}`. The answer gives the
   clip's length: it must end before the next line starts; if not, shorten the text or move the next line, never speed
   the clip past 1.15x. (Not run in the test: no service on the test machine.)
6. Cameras: `standard_shots {"subjects": ["Alex", "Steve"], "from": T, "to": T+280, "tick": T+40, "shots": ["wide",
   "single_a", "single_b"], "side": "left", "focus": true}` places the three cameras on one side of the line between
   them (the 180 degree rule) and cuts the range into three equal shots. Ask for each camera type once: asking for
   `single_a` twice gives only one. Read the answer: `ruleKept` true, `crossings` empty. The wide is about 7 blocks
   away and the singles about 2.5 from their person: tight, that is the point of a close-up.
7. Retime and repeat shots with the storyboard (`edit_shots`, cameras by name, ranges follow each other):
   `batch {"calls": [
     {"tool": "edit_shots", "arguments": {"action": "update", "shot": "Wide shot", "from": T, "to": T+20}},
     {"tool": "edit_shots", "arguments": {"action": "update", "shot": "Single on Alex", "from": T+20, "to": T+85}},
     {"tool": "edit_shots", "arguments": {"action": "update", "shot": "Single on Steve", "from": T+85, "to": T+155}},
     {"tool": "edit_shots", "arguments": {"action": "add", "camera": "Single on Alex", "name": "Alex again", "from": T+155, "to": T+255}},
     {"tool": "edit_shots", "arguments": {"action": "add", "camera": "Wide shot", "name": "Wide end", "from": T+255, "to": T+280}}]}`.
   Each cut falls about 5 ticks after the end of a line.
8. Checks: `check_film {}`; `contact_sheet {}` shows start, middle and end of every shot: each close shot shows the
   speaker, not the listener, and the subtitle is readable. `render_frames {"ticks": [T+10, T+60, T+120, T+200,
   T+268]}` for a closer look.
9. `export_film {"name": "door", "resolution": "FULL_HD_1080", "fps": 30, "loudness": -14}`, then `get_sequence {}` until
   `state` is `done` (it has no `wait`: call it every 10 to 20 seconds). The file is in `file`. If `soundMissing` is
   true, read `warnings`.

**Expected:** a 14 second 16:9 film; the camera is on Alex while Alex speaks, on Steve while Steve speaks, the cut is
just after the line; the subtitles stay on screen for their line and nothing else.

## 3. An action scene: a fight, slow motion and bullet time

**Goal:** about 14 seconds with the slow motion. A knight strikes, the raider dodges, the second blow lands, slow
motion on the hit, a shockwave. Three cameras. 16:9, 60 fps. For a vertical version (TikTok) keep the action and move
every camera back to 9 to 12 blocks with `fov` 60 to 65, see `directing.md`, "Vertical".

Timeline from `T`: guard 0 to 56; first slash 58; dodge 56 to 100; uppercut 100; the hit lands at 108; slow motion
92 to 140; a one second freeze at 106; end at 180.

1. Copy `af_box_guard.json`, `af_slash.json`, `af_matrix_dodge.json`, `af_uppercut.json`, `af_fall_back_ko.json`.
   Check with `list_emotes {}`.
2. Two actors 3 blocks apart, facing each other, the knight with a sword (a fight at 3 blocks keeps the two bodies
   apart, which `check_film` checks as `overlap`):
   `batch {"calls": [
     {"tool": "edit_actor", "arguments": {"action": "add", "name": "Knight", "skin": "ari.png", "x": 4.5, "z": -30.5, "yaw": 0, "mainHand": "minecraft:iron_sword", "tick": T}},
     {"tool": "edit_actor", "arguments": {"action": "add", "name": "Raider", "skin": "kai.png", "x": 4.5, "z": -27.5, "yaw": 180, "tick": T}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Knight", "tick": T, "type": "CUSTOM_EMOTE", "param": "af_box_guard", "duration": 58}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Raider", "tick": T, "type": "CUSTOM_EMOTE", "param": "af_box_guard", "duration": 56}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Knight", "tick": T+58, "type": "CUSTOM_EMOTE", "param": "af_slash", "duration": 40}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Raider", "tick": T+56, "type": "CUSTOM_EMOTE", "param": "af_matrix_dodge", "duration": 44}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Knight", "tick": T+100, "type": "CUSTOM_EMOTE", "param": "af_uppercut", "duration": 80}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Raider", "tick": T+104, "type": "HURT", "duration": 10}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Raider", "tick": T+108, "type": "CUSTOM_EMOTE", "param": "af_fall_back_ko", "duration": 72}}],
    "state": true}`.
   Slash and uppercut are blows in the air: they do not reach 3 blocks. Close the distance for the second blow: the
   knight stays until T+88 and steps in just before the uppercut (a key needs `x` and `z` both):
   `edit_actor_keyframe {"action": "add", "actor": "Knight", "tick": T+88, "x": 4.5, "z": -30.5}` and the same at
   `T+96` with `"z": -29.2`. `af_fall_back_ko` lies the raider on his back: he rests on the ground, no change needed.
3. Take the ids from `scene_state {}`; below `K` and `R` stand for `actor:<knight id>` and `actor:<raider id>`.
   Sound: `edit_audio_clip {"action": "add", "file": "sound:minecraft:entity.player.attack.sweep", "start": T+62,
   "anchor": "ENTITY", "entity": "K"}` and the same with `sound:minecraft:entity.player.attack.crit` at T+108 on `R`.
4. Cameras (a camera never inside an actor: `check_film` says `camera_in_entity`):
   - Wide, from the side: `edit_camera {"action": "add", "type": "STATIC", "name": "Wide", "x": 10.5, "y": -58, "z": -29,
     "yaw": 90, "pitch": 6, "fov": 60}` (yaw 90 looks west, the fighters line up across the picture).
   - Side follow with a handheld feel: `edit_camera {"action": "add", "type": "FOLLOW", "name": "Side", "target": "K",
     "followMode": "SIDE", "distance": 4, "height": 0.4, "smoothing": 0.4, "handheld": "running"}`.
   - Impact, a profile of both, 3.5 blocks to the side of the middle of the fight: `edit_camera {"action": "add",
     "type": "STATIC", "name": "Impact", "x": 8, "y": -58.6, "z": -28.4, "yaw": 90, "pitch": 3, "fov": 55}`. Do not
     park it beside the knight: his body then fills the edge of the picture.
   Cuts: `edit_cut {"action": "add", "tick": T, "camera": "Wide"}`, `{"tick": T+56, "camera": "Side"}`, `{"tick":
   T+100, "camera": "Impact"}`, `{"tick": T+140, "camera": "Wide", "transition": "DISSOLVE", "transitionTicks": 10}`
   (all `edit_cut {"action": "add", ...}`; no blend on a hard cut), then `edit_cut {"action": "end", "tick": T+180}`.
5. Slow motion around the hit (speed keys: 0.1 to 8, a `ramp` key changes smoothly to the next one):
   `edit_speed {"action": "set_key", "tick": T+92, "speed": 1, "ramp": true}`, `{"tick": T+100, "speed": 0.25}`,
   `{"tick": T+124, "speed": 0.25, "ramp": true}`, `{"tick": T+140, "speed": 1}` (each one a `set_key`). Keep the game
   sounds from dropping too low: `edit_speed {"action": "set_sounds", "soundMin": 0.6, "soundMax": 1.2}`.
6. A freeze on the hit: `edit_speed {"action": "add_freeze", "tick": T+106, "seconds": 1}` holds the picture for a
   second. `orbit` and `push` ask the camera to turn around its target while it holds (bullet time), but in 1.4.7
   exports the camera did not move in the test: look at the draft, and keep the plain freeze when nothing moves.
7. Effects, on the ground surface: `edit_scene_fx {"action": "add", "type": "SHOCKWAVE", "x": 4.5, "y": -60, "z": -27.5,
   "start": T+108, "end": T+130}`; `edit_scene_fx {"action": "add", "type": "PARTICLES", "particle": "minecraft:crit",
   "shape": "SPHERE", "x": 4.5, "y": -58.5, "z": -27.5, "start": T+108, "end": T+122, "values": {"rate": 30, "radius":
   0.3, "lifetime": 12, "size": 0.4, "max_screen": 5}}` (`max_screen` keeps a close particle under 5 % of the frame
   height); `edit_effect {"action": "add", "type": "FLASH", "tick": T+108}`.
8. Checks: `check_film {}` (the FOLLOW camera has no keyframes for `check_camera_path`); `render_frames {"ticks": [T+30,
   T+80, T+104, T+118, T+135, T+170], "effects": "none"}`. Particles are drawn only while the replay plays: judge them
   on a draft. Look for the sword crossing a head, the knight inside the raider, the raider cut by the frame edge.
9. `start_export {"name": "duel", "resolution": "FULL_HD_1080", "fps": 60, "motionBlur": 0.4, "blurSamples": 4}`
   (the cut track is the range). A draft first at `HD_720`, 30 fps. The file name carries the replay range
   (`duel_00m00s-00m09s`), the film itself is longer (about 14.7 s here with the slow motion and the freeze).

**Expected:** guard, a slash that misses, a dodge, the uppercut at slow speed, a one second hold on the impact with a
shockwave and a flash, the raider on the ground.

## 4. A posed photo

**Goal:** a picture of one character in a hero pose, on a gradient background, with studio lights. PNG, 16:9 (use
`SQUARE` or `FOUR_FIVE` for a social post). Do the photos after the film: the photo scene stays shown (see
`workflow.md`, "Photo mode").

1. Copy `af_pose_hero.json` (a hold of 40 ticks).
2. An actor on the ground, posed: `edit_actor {"action": "add", "name": "Mira", "skin": "zuri.png", "x": 12.5, "z": 4.5,
   "yaw": 180, "tick": T}`; its answer gives the id. `edit_actor_action {"action": "add", "actor": "Mira", "tick":
   T, "type": "CUSTOM_EMOTE", "param": "af_pose_hero", "duration": 120}`. The pose is complete at T+40: the photo is
   taken at `T+60`.
3. `get_photo {}` lists the subjects to choose from (`actor:<id>`, or the UUID of a recorded player; never `recorder`).
4. `photo_setup {"subjects": ["actor:<id>"], "onlySubjects": true, "tick": T+60, "frame": true, "format": "LANDSCAPE",
   "background": "GRADIENT", "color": "#1b2a49", "color2": "#6c8ebf", "gradientAngle": 90, "lights": "THREE_POINT",
   "lightIntensity": 1, "groundShadow": true, "shadowOpacity": 0.5, "grade": "CINEMATIC", "output": "PNG"}`.
   `frame: true` puts the camera in front of the subject; `orbitYaw` and `dolly` then move it around.
5. `photo_render {"name": "mira_hero"}`, then `get_photo {}` until `render.state` is `done`; `render.file` names the
   picture (`photo/mira_hero.png` in the export folder). Open it. The character is whole in frame with space around the
   head, and in the hero pose: the emote does show in a photo.
6. Keep the look: `save_photo_preset {"name": "hero studio"}`; the next photo is `apply_photo_preset` and a new
   subject.

**Expected:** a PNG at the size of the format (1920x1080 for `LANDSCAPE` at scale 1), the character lit from three
sides on a blue gradient with a soft shadow, nothing else of the world.

## 5. A music clip

**Goal:** 20 seconds cut to a track: two dancers, a camera change every four beats, slow motion on the drop and a
title on the last bar. 16:9, 60 fps, sound at -14 LUFS.

1. `list_files {"kind": "audio"}` gives the track (the person puts it in `justreplay/audio/`).
   `edit_audio_track {"action": "add", "name": "Music"}`, then `edit_audio_clip {"action": "add", "file": "theme.ogg",
   "track": "Music", "start": T, "fadeOut": 40}` (the answer has the clip `id`), then `detect_beats {"clip": "<clip
   id>"}`: note `bpm`, the beat ticks (`beats`) and the bars (`downbeats`). A beat is `1200 / bpm` ticks long: 120 bpm
   gives 10 ticks. A track made of drums only can put the first downbeat on any beat: take the bar line from the ear
   or from `beatTicks`.
2. Game sounds under the music: `set_audio_mix {"gameVolume": 0.15, "loudness": -14}`.
3. Two actors as in example 2, then a loop on each, sped up so one cycle fits a beat. `af_disco_point` lasts 16 ticks;
   at 120 bpm, speed = 16 / 10 = 1.6: `edit_actor_action {"action": "add", "actor": "Mira", "tick": T, "type":
   "CUSTOM_EMOTE", "param": "af_disco_point|1.6", "duration": 400}` and `af_jump_joy` (14 ticks, `|1.4`) on the
   second. Change emotes on a downbeat with the next action. The dancers face south: stand the cameras south of them.
4. Cameras start from the current view, so first `set_camera {"x": 5.5, "y": -58.5, "z": -25, "yaw": 180, "pitch": 5,
   "fov": 70}` (in front of the dancers, a normal lens). Then, each one over the whole range so a cut to it shows
   another part of its move: `camera_preset {"preset": "ORBIT", "subject": [..eyes..], "tick": T, "duration": 400,
   "degrees": 360, "radius": 5, "height": 1}`, then `CRANE` (`height` 5), `TRAVELLING` (`distance` 3: it slides sideways
   without changing its aim, so a long slide loses the dancers) and `DOLLY_ZOOM`, all on the same subject. The answer
   gives each camera's name (`Camera 2`...).
5. Cut on the beat: `cut_on_beats {"cameras": ["Camera 2", "Camera 3", "Camera 4", "Camera 5"], "from": T, "to":
   T+400, "every": 4, "blend": 0, "transitionPreset": "cut"}`: first beat on the first camera, a cut every four
   beats, and one more cut at `to`. Take that last one off and close the track: `edit_cut {"action": "remove", "tick":
   T+400}`, `edit_cut {"action": "end", "tick": T+400}`, and read `trackEnd` in the answer: if it is not T+400 the
   export will run to the end of the replay.
6. The drop (the downbeat after the build, say tick D): slow motion that comes back on the beat: `edit_speed
   {"action": "slowmo_on_beat", "from": D, "to": D+80, "speed": 0.4, "toSpeed": 1, "every": 4, "lead": 8}`. Cut to a
   close camera at D if you like.
7. Title on the last bar, a flat title that every camera shows the same way: `edit_overlay {"action": "add", "type":
   "TEXT", "anchor": "SCREEN", "text": "NIGHT SHIFT", "screenX": 0.5, "screenY": 0.5, "pivot": "CENTER", "screenSize":
   0.12, "start": T+330, "end": T+400, "fadeIn": 6, "fadeOut": 30, "inAnim": "POP", "outAnim": "FADE", "glow": true}`;
   `set_effects {"fadeIn": 10, "fadeOut": 40}`. A `PARTICLE_TEXT` in the air reads backwards or upside down from some
   cameras (a crane looking down): leave it for a shot you have looked at.
8. Checks: `check_camera_path {"camera": "project"}` (every camera is live, so every path counts), `check_film {}`,
   `contact_sheet {}`, `render_frames` at one tick of each cut. In the preview, cuts land on the kick.
9. `start_export {"name": "night_shift", "resolution": "FULL_HD_1080", "fps": 60, "loudness": -14}`.

**Expected:** a clip of about 22 seconds with the slow motion, a cut every four beats, a short slow motion at the drop
that snaps back on the beat, the title on the last bar, fades at both ends.

## 6. A vertical thumbnail

**Goal:** a 9:16 picture (1080x1920) of a character with a title, for a phone cover or a story. A PNG.

1. An actor in a still pose as in example 4: `af_pose_peace` or `af_pose_up`, photo tick `P`.
2. A camera for it, 6 to 7 blocks away with a narrow field: `edit_camera {"action": "add", "type": "STATIC", "name":
   "Cover", "x": 4.5, "y": -58.9, "z": -37.5, "yaw": 0, "pitch": 3, "fov": 40}` (the actor stands at z -30.5, facing
   it), `edit_cut {"action": "add", "tick": P, "camera": "Cover"}`. Nearer than 5 blocks the character fills the
   frame down to the feet and the title lands on the legs. To move it later give `x`, `y` and `z` together.
3. Vertical framing from the 16:9 master: `set_framing {"aspect": "VERTICAL", "follow": "Mira"}` keeps the actor inside
   the 9:16 window.
4. Title, in the lower part but above the 20 % the phone apps cover: `edit_overlay {"action": "add", "type": "TEXT",
   "anchor": "SCREEN", "text": "FIRST NIGHT", "screenX": 0.5, "screenY": 0.72, "pivot": "CENTER", "screenSize": 0.06,
   "start": P-1, "end": P+2, "glow": true}`.
5. Check at the real size, and take the picture: `render_export_frame {"tick": P, "aspect": "VERTICAL", "resolution":
   "FULL_HD_1080"}` draws the 1080x1920 frame, writes it as a PNG in the export folder (`path` in the answer) and
   returns a small copy. The character is whole, the head sits in the upper third, the title is clear of the top
   15 % and the bottom 20 %.
6. That PNG is the deliverable. `start_export` with `format: "png"` writes a numbered sequence in a folder, not one
   file (a tick is several frames), and refuses a range of one tick or fewer than 10 fps: use it only for a sequence
   (`"transparent": true` for RGBA, only the entities stay).

**Expected:** one 1080x1920 PNG with the character centred and the title below it, nothing in the phone's button zones.

## 7. A trailer of a build

**Goal:** 20 seconds that sell a base: a wide shot with the title, the tower, the house, a reveal. Four shots, two
dissolves, a lower third. 16:9, no music (add some as in example 5).

1. Look first: `get_state`, `list_markers {}` (the person's own notes), `render_frames` of a few ticks through a free
   camera (`camera: "free"` with `x`, `y`, `z`) over the base, then `get_block` or `ground_height {"x": .., "z": ..,
   "radius": 0}` for the ground. Note the middle of each build and its height.
2. Plan on paper (`directing.md`): wide 0 to 110, tower 110 to 220, house 220 to 310, reveal 310 to 400.
3. One call builds it all (`create_shots`, one undo step). A camera that must start from a chosen spot is written with
   `keyframes` (`y` is the eye); presets start from `start` (the feet) or six blocks south of the subject:
   `create_shots {"replace": true, "shots": [
     {"name": "Establishing", "from": 0, "to": 110, "camera": {"keyframes": [{"tick": 0, "x": -6, "y": -52, "z": -10, "yaw": -46, "pitch": 9, "fov": 60}, {"tick": 110, "x": 0, "y": -53, "z": -4, "yaw": -46, "pitch": 9, "fov": 60}]}},
     {"name": "Tower", "from": 110, "to": 220, "transition": "dissolve", "transitionSeconds": 0.4, "camera": {"preset": "orbit", "subject": [29.5, -50, 11.5], "radius": 18, "degrees": 80, "height": 6, "start": [29.5, -60, -7], "fov": 55}},
     {"name": "House", "from": 220, "to": 310, "camera": {"preset": "travelling", "subject": [15, -58, 15], "start": [3, -60, 3], "distance": 12, "fov": 55}},
     {"name": "Reveal", "from": 310, "to": 400, "transition": "dissolve", "transitionSeconds": 0.4, "camera": {"preset": "crane", "subject": [18, -57, 14], "start": [2, -60, 26], "height": 9, "fov": 60}}],
    "titles": [{"template": "title", "text": "HOME BASE", "tick": 12}, {"template": "lower_third", "text": "The Tower", "subtitle": "Built in one night", "tick": 130}]}`.
4. `contact_sheet {}` before anything else: it is the check that matters here. A first try with the `establishing`
   preset ended with the camera inside the house, and both `check_camera_path` and `check_film` said `clear`: a room
   has air at the eye. The opener above is written by hand for that reason. Each shot must show its subject, and no
   shot may begin on the same framing as the one before.
5. A title of `create_shots` lasts 100 ticks and has no `end`: a lower third that outlives its shot is cut with
   `edit_overlay {"action": "update", "overlay": "<id from get_project sections overlays>", "end": 205}`. `replace: true`
   clears the storyboard and the script sounds, not the titles: `undo` before building again.
6. `check_film {}`, then a draft: `export_film {"name": "base_trailer", "resolution": "HD_720", "fps": 30}` and
   `get_sequence {}` until `done` (about 2 minutes for 20 seconds at this size), then the real one at 1080p.

**Expected:** a 19.6 second film: the base from afar with its title, the tower, the front of the house along the
pond, a rise that shows the whole base; the lower third appears while the tower is on screen.

## 8. A comic scene with expressions

**Goal:** 16 seconds, two characters: Alex shows a potato as "the rarest diamond", Steve is not fooled. Setup, a
pause, the punchline, the reaction, a tag. Subtitles, brows that act. 16:9.

The beats (from `T`): Alex's line T+20 to T+80 (Steve's brows go skeptical at T+60), Steve looks at the object T+80 to
T+105, his line T+105 to T+150 ("That is a potato."), Alex shocked T+150 to T+230 (hold the shot, the pause is the joke),
Alex "...A rare potato." T+230 to T+285, Alex's facepalm and Steve's laugh from T+290.

1. Eyebrows must be on in the person's settings (Just Replay settings, Editor, 3D eyebrows: no tool switches it). Copy
   `af_talk_a`, `af_listen`, `af_present_items`, `af_shrug`, `af_shock`, `af_facepalm`, `af_laugh`, `af_idle`.
2. One `batch` for the cast and the acting (`param` of `EXPRESSION` is `name|ticks|intensity`; `list_expressions`
   names them: neutral, surprised, angry, sad, worried, happy, skeptical, focused, shocked, tired):
   `{"tool": "edit_actor", "arguments": {"action": "add", "name": "Alex", "skin": "alex.png", "x": 4.5, "z": -30.5, "yaw": 0, "mainHand": "minecraft:potato", "tick": T}}`,
   the same for Steve (z -27.5, yaw 180); for each: `{"tool": "edit_face", "arguments": {"action": "auto_place",
   "actor": "Alex"}}` then `{"action": "update", "actor": "Alex", "brows": true}`; then the actions:
   Alex `af_idle` T to T+20, `af_talk_a` T+20 (60), `af_present_items` T+80 (70), `af_shock` T+150 (80) with `EXPRESSION`
   `shocked|80|1.3`, `af_talk_a` T+230 (55), `af_facepalm` T+288 (60); Steve `af_listen` T+20 (85) with `EXPRESSION`
   `skeptical|90|1` at T+60, `af_shrug` T+105 (50), `af_listen` T+150 (140), `af_laugh` T+290 (50) with `EXPRESSION`
   `happy|50|1` (an `EXPRESSION` action needs no `duration`: the ticks are in `param`). With `"state": true` at the end of
   the batch, `problems` must be empty. `check_film` may list the hidden recorder (the player's name) overlapping someone: ignore it.
3. Cameras: `standard_shots {"subjects": ["Alex", "Steve"], "from": T, "to": T+330, "tick": T+40, "shots": ["wide",
   "single_a", "single_b"], "side": "left", "focus": true}`, then the storyboard of example 2 with these ranges: wide
   T to T+20, Alex T+20 to T+80, Steve T+80 to T+155, Alex again T+155 to T+295 (the whole reaction in one shot: do not
   cut away from a held face), wide T+295 to T+340.
4. Subtitles, one per line, each ending a few ticks before the cut: `edit_subtitle {"action": "add", "text": "Behold!
   The rarest diamond!", "start": T+22, "end": T+78, "background": true}`, "That is a potato." T+108 to T+152,
   "...A rare potato." T+232 to T+286.
5. Checks: `check_film {}`, then `render_frames` at T+10, T+50, T+95, T+135, T+190, T+262, T+320 and look at the faces:
   the potato is in the hand and the face is on screen when the line is said, the skeptical brow shows in Steve's
   close shot, the shock is held, nobody's arm is in a head.

**Expected:** a calm wide, Alex proud with the potato, Steve's eyebrow going up before he speaks, a short silence, the
flat line, Alex frozen in shock for a beat before the answer, the facepalm and the laugh together on the last shot.

## 9. One long shot (no cut)

**Goal:** 10 seconds in one take: the camera starts high and wide behind a character walking to a house, glides beside
her and ends on her face as she turns and waves. One PATH camera, no cut.

1. An actor and her walk: `edit_actor {"action": "add", "name": "Mira", "skin": "zuri.png", "x": 2.5, "z": 2.5, "yaw":
   -63, "tick": T}`, then `walk_actor {"actor": "Mira", "to": [14.5, -60, 8.5], "tick": T+20, "facing": 180}`: the answer
   has `arrivalTick` (83 here, 13.4 blocks at 0.213 blocks a tick) and the legs follow the distance.
2. Her gesture at arrival: `edit_actor_action {"action": "add", "actor": "Mira", "tick": T+88, "type": "WAVE",
   "duration": 70}` and, with eyebrows on, an `EXPRESSION` `happy|70|1` at the same tick.
3. The camera: `edit_camera {"action": "add", "type": "PATH", "name": "Sequence", "lookAt": "actor:<id>"}` (no `fov`
   here: it is on the keys) keeps it aimed at her all along, so the keys only place the eye:
   `edit_camera_keyframe {"action": "add", "camera": "Sequence", "tick": T, "x": -4, "y": -55.5, "z": -4, "fov": 65}`,
   then T+60 `(9, -58.8, -1)` fov 55, T+120 `(18, -59, 3)` fov 50, T+200 `(14.5, -58.7, 5.4)` fov 42. The size
   of the shot goes from wide to close by distance and field of view together, never by a cut.
4. `edit_cut {"action": "add", "tick": T, "camera": "Sequence"}`, `edit_cut {"action": "end", "tick": T+200}`.
5. Checks: `check_camera_path {"camera": "project"}` (this one has keyframes) must be `clear`. `check_film` samples to
   the end of the replay: read only the issues before T+200. `render_frames` at T+5, T+45, T+85, T+120, T+160, T+198:
   she is in frame in all of them, the horizon stays level, the last frame is a medium close-up of her face with the
   wall behind her, not inside it.
6. Draft then final export of T to T+200.

**Expected:** one continuous move from a roof-high view of the path to the doorstep, the walker never leaves the frame,
no cut, the wave on the last second.

## What to do when a check fails

| Symptom | Fix |
|---|---|
| `check_camera_path` returns spans | `undo {}`, raise `height`, widen `radius`, move the keyframe; check again |
| `camera_in_block` or `camera_in_entity` in `check_film` | move that camera (a static one: its `x, y, z`; a path: its keyframes), never the actors to suit it |
| `same_skin` | give the second actor another `skin` |
| `overlap` or `in_head` | move one actor, or change an emote (`emotes.md`) |
| Subject hidden behind blocks | another side of the line (`side` of `standard_shots`), or a higher camera |
| `render_frames` shows missing terrain | more `warmup` (a big camera jump), not a new camera |
| A line ends after the next cut | shorten the text or move the cut; never speed a voice clip past 1.15x |
| Anything else, or a message you do not know | `troubleshooting.md` |
