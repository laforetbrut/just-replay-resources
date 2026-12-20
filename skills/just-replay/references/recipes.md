# Scene recipes

Each step is one tool call, arguments as JSON. Numbers are examples: take positions from the replay
(`get_entity`, `get_entity_track`, `ground_height`) and ticks from its length (`get_state`). Check every argument
name against `tools.md` when in doubt. Times are ticks (20 a second).

## 1. Orbit around a character with a title, exported 5 seconds

Goal: the camera turns around the player for 5 s (100 ticks) while a title shows, one MP4.

1. `get_state {}`: a replay is open? Else `list_replays {}` and `open_replay {"replay": "<id>"}`.
2. Pick the start tick `T` (a marker: `list_markers {}`; else a moment where the player stands still enough:
   `get_entity_track {"id": "recorder", "from": T, "to": T+100}` shows how far it moves). If it moves more than a
   block or two, the fixed orbit of step 4 loses it: use a FOLLOW camera with `followMode: "ORBIT"` instead
   (SKILL.md, step 4) and skip to step 5.
3. `get_entity {"id": "recorder", "tick": T}` gives the feet, say `{"x": 10.5, "y": 64, "z": -3.2}`.
4. `seek {"tick": T}`, then `camera_preset {"preset": "ORBIT", "subject": [10.5, 65.5, -3.2], "tick": T,
   "duration": 100, "degrees": 180, "radius": 6, "height": 1.5}`. The subject is the eyes (feet + 1.5).
   The answer names the new camera; it is selected, so the export follows it.
5. `check_camera_path {"camera": "project", "from": T, "to": T+100}`: `clear: true` is what you want. Through
   blocks? Call `undo {}` and try a bigger `radius`, a higher `height` or fewer `degrees`.
6. `render_frames {"ticks": [T, T+50, T+99]}` and look: subject in frame on each one?
7. `edit_overlay {"action": "add", "type": "TEXT", "anchor": "SCREEN", "text": "THE BASE", "screenY": 0.25,
   "screenSize": 0.08, "start": T+10, "end": T+90, "fadeIn": 10, "fadeOut": 10, "inAnim": "FADE"}`.
   `render_frame {"tick": T+40}` shows it.
8. `start_export {"from": T, "to": T+100, "name": "base_orbit", "resolution": "HD_720", "fps": 30}`, then
   `get_export {"wait": true}` until `done` is true. The file is in the `justreplay/exports/` folder of
   the game directory (`list_exports {}` lists it). The video follows replay time: 100 ticks make 5 s at any fps.

## 2. Two-shot dialogue between two actors

1. Two actors facing each other (yaw: 0 looks south, so the one in the north looks south), standing on the
   ground (no `y`), with their gestures, in one batch that answers with the scene's state:
   `batch {"calls": [
     {"tool": "edit_actor", "arguments": {"action": "add", "type": "player", "name": "Alex", "x": 20, "z": 3, "yaw": 0}},
     {"tool": "edit_actor", "arguments": {"action": "add", "type": "player", "name": "Steve", "x": 20, "z": 7, "yaw": 180}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Alex", "tick": 40, "type": "WAVE", "duration": 30}},
     {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Steve", "tick": 100, "type": "POINT", "duration": 20}}],
    "state": true}`.
   `state.actors` gives each one's `feet` and `keyIssues`; `state.problems` what a viewer would notice.
2. Cameras: a wide shot from the side and two over-the-shoulder shots, as static cameras of `create_shots`:
   `create_shots {"shots": [
     {"name": "Wide", "from": 20, "to": 80, "camera": {"static": {"x": 26, "y": 71.6, "z": 5, "yaw": 90, "pitch": 5, "fov": 60}}},
     {"name": "Over Steve", "from": 80, "to": 140, "transition": "dissolve", "transitionSeconds": 0.5,
      "camera": {"static": {"x": 20.6, "y": 72, "z": 8.2, "yaw": 175, "pitch": 8, "fov": 50}}}]}`.
3. Subtitles: `edit_subtitle {"action": "add", "text": "Over there!", "start": 100, "end": 140}`. A line spoken
   by an actor: `edit_audio_clip {"action": "add", "file": "line.ogg", "start": 100, "entity": "actor:<id>"}` is heard
   from the actor, on its side of the picture. The actor talks while its line plays (head with the voice, hands
   gesturing; `edit_actor {"action": "update", "actor": "Alex", "talkMotion": false}` keeps it still), and the other
   one can watch whoever speaks: `edit_actor_action {"action": "add", "actor": "Steve", "tick": 0, "type": "LOOK_AT",
   "param": "speaker|head"}`. To bring someone in around a wall or a tree: `walk_actor {"actor": "Steve", "to": [24, 71,
   9], "tick": 60, "facing": 90}` (refused with the reason when there is no way on foot).
   `scene_state {"tick": 110}` tells whether both stand in the frame of the second shot (`onScreen`).
4. `render_preview {}`, `get_sequence {}` until done, then `export_film {"name": "dialogue"}`.

## 3. Trailer cut to music

1. `list_files {"kind": "audio"}` gives the music files (put by the person in `.minecraft/justreplay/audio/`).
2. `edit_audio_clip {"action": "add", "file": "theme.ogg", "start": 0, "fadeOut": 40}`.
3. `detect_beats {"clip": "<clip id from step 2>"}` gives `bpm`, `beats` and `downbeats` in replay ticks, and
   stores the beat grid on the clip.
4. Shots: several `camera_preset` moves (different presets and subjects), then `edit_cut {"action": "add",
   "tick": <near a downbeat>, "camera": "<camera>", "snap": "bar", "transition": "CUT"}` for each change of camera.
   `snap: "bar"` puts each cut on the nearest downbeat.
5. Grade and fades: `set_effects {"fadeIn": 20, "fadeOut": 30}`; a title card at the end with `edit_overlay`
   (`anchor: "SCREEN"`) or `create_shots` `titles` (`template: "title"`).
6. Lower the recorded sound under the music: `set_audio_mix {"gameVolume": 0.3}`.
7. `start_export {"name": "trailer", "resolution": "FULL_HD_1080", "fps": 60}` (no range: the cut track).
   Several replays in one film: `start_sequence_export {"parts": [...], "music": "theme.ogg"}`, followed by
   `get_sequence`.

## 4. Transparent YouTube thumbnail

With the photo tools (`get_photo`, `photo_setup`, `photo_render`):

1. `get_photo {}` lists the scene and the subjects to choose from. Subjects are `actor:<id>` or the UUID of a
   recorded entity (the recorder's UUID is in `list_players`); `recorder` is not accepted here.
2. `photo_setup {"subjects": ["<uuid>"], "onlySubjects": true, "frame": true, "format": "THUMBNAIL",
   "background": "TRANSPARENT", "lights": "THREE_POINT", "groundShadow": true, "output": "PNG"}`. Pose the
   subject first if wanted (`list_parts`, `set_pose_key`, `apply_pose`).
3. `photo_render {"name": "thumb"}`, then `get_photo {}` until it says the file is written. Look at it.
4. `save_photo_preset {"name": "thumbnail look"}` keeps the setup for the next one.

Without the photo tools: aim the camera (`set_camera`, `edit_camera_keyframe` at one tick), then
`start_export {"from": T, "to": T+1, "format": "png", "transparent": true, "background": "SKY_AND_WORLD",
"width": 1280, "height": 720, "name": "thumb"}`: RGBA PNG frames where only entities stay.

## 5. Particle text and light on a hero shot

1. `edit_scene_fx {"action": "add", "type": "PARTICLE_TEXT", "text": "VICTORY", "particle": "minecraft:dust",
   "color": "#FFC040", "entity": "recorder", "start": T, "end": T+80, "values": {"offset_y": 3, "scale": 0.1}}`.
2. `edit_light {"action": "add", "x": 12, "y": 68, "z": -6, "aimAt": [10.5, 65, -3.2], "color": "#FFE0B0",
   "start": T, "end": T+80, "values": {"intensity": 1.5, "cone": 35}}`.
3. A new particle text is sharp: it shows on any `render_frame`, paused or not, with full letters. For a long text
   or a far shot keep `textDensity` on AUTO; DENSE or ULTRA for a close-up, `textStyle` OUTLINE for hollow letters.
   Other particle effects only spawn while the replay plays: `set_playback {"playing": true, "until": T+40}` before
   a `render_frame`, or judge them in the export.

## 6. Film a new scene by playing the character

Needs *Let AI assistants drive my player* on, and no replay open (the person is in a world). On a server, check its
rules on bots first.

1. `drive_status {}`: `canDrive: true`? Note the position and `entitiesInSight`.
2. `start_recording {}`.
3. `drive_follow_path {"points": [[8, 64, 0], [8, 64, 8]], "sprint": true, "wait": true}`,
   `drive_look {"entity": "<id from entitiesInSight>", "ticks": 40, "wait": true}`.
4. `stop_recording {"name": "Run to the village"}`, then `open_replay {"replay": "<id>"}` and edit as above.

## 7. A camera that keeps a walking mob in frame, checked through its eyes

1. `list_entities {"tick": T}`: pick the mob, note its id and position.
2. `edit_camera {"action": "add", "type": "STATIC"}` (or a path camera from `camera_preset`); the answer names it.
3. `studio_edit {"action": "create", "type": "camera_target", "camera": "<camera>", "x": 12, "y": 65, "z": 4,
   "tick": T}`, then `studio_edit {"action": "attach", "id": "<target id>", "entity": "<mob uuid>"}`: the camera
   now turns to follow the mob.
4. `render_frames {"ticks": [T, T+40, T+80]}` and look. To show the person, `camera_view {"action": "enter",
   "camera": "<camera>"}`, then `{"action": "leave"}`.

## 8. Lights by hand: a head light that follows an actor, then a photo with its own rig

1. `edit_light {"action": "add", "x": 8, "y": 68, "z": 2, "aim": "TARGET", "aimTarget": "actor:<id>",
   "aimPart": "HEAD", "values": {"intensity": 3, "cone": 25}}`. `render_frame {"tick": T}` to judge it.
2. Photo of the same moment: `photo_setup {"subjects": ["actor:<id>"], "frame": true, "background": "GRADIENT"}`,
   `photo_lights {"action": "editable"}` (the rig becomes lights you can move), then `photo_lights {"action":
   "update", "light": "<name>", "position": [6, 67, 0], "aimPoint": [8, 66, 3]}`.
3. `photo_render {}`, then `get_photo {}` until the file is written. `photo_lights {"action": "copy_to_scene"}`
   puts the same lights into the film when the person likes them.

## 9. Retime a finished edit on the timeline

1. `timeline_tracks {"groups": ["texts", "scene_fx"]}`: blocks with ids, start, end and fades.
2. Push two titles one second later together: `timeline_edit {"action": "move", "ids": ["<a>", "<b>"],
   "delta": 20}`.
3. Shorten an effect and fade it out: `timeline_edit {"action": "set_range", "id": "<fx>", "start": 200,
   "end": 260, "fadeOut": 10}`. Each call is one `undo` step.

## 10. Pick the video format, then export it

Choose from **where the video will be seen** first, then from the screen (`get_screen`). Say the choice in one
line; the person can always ask for something else.

- Their own screen (or a wallpaper): the ratio and real size of the screen that shows the game (`gameScreen`), at
  most what the computer renders (`maxRenderSide`).
- YouTube or a computer: 16:9. TikTok, Shorts, Reels: 9:16, 1080x1920. Instagram posts: 1:1 or 4:5. Discord: 16:9,
  1080p or less, short enough for their file size limit (ask which limit applies to them: it changes).
- No answer: the ratio of the screen that shows the game. An ultrawide or a vertical screen does not make an
  ultrawide or vertical video for other people: most players and sites show 16:9 and add black bars around anything
  else, so say that and propose 16:9 unless the video is for that screen.
- Frames per second: 60 by default, 30 for a slow computer or a file size limit, 120 only when asked and the
  screen's `refreshRate` is 120 or more.
- Before 4K or a long export: free disk (`freeDiskMB`), memory and video memory in `get_screen`, then a 2 second
  test export first.

`get_export_settings` gives the person's own export settings and the size each `aspect` gives: start from them when
they have set a format. What the export really does: `start_export` renders the picture at an `aspect` (`WIDE`
16:9, `VERTICAL` 9:16, `SQUARE`, `PORTRAIT` 4:5, `CINEMA` 21:9, short side from `resolution`), at `width` x `height`
(16 to 7680 a side) or at a `resolution` (`WINDOW`, `HD_720`, `FULL_HD_1080`, `QHD_1440`, `UHD_2160`, all 16:9),
whatever the window's shape: a
vertical video from a wide window renders vertical, with the camera's view at that shape, never stretched. Only
when the graphics card cannot render that size (a side above `maxRenderSide`) does it render smaller in the same
shape and FFmpeg scales it up, still never stretched: check one frame. Give even sizes
(H.264 crops an odd edge). The photo mode renders pictures at its formats.

A 16:9 film and its vertical version come from one project: `set_framing {"aspect": "VERTICAL", "follow": "camera"}`
keeps the subject of each shot in the 9:16 window (`set_key` with `offset` moves the window by hand), then
`render_export_frame {"aspect": "VERTICAL", "tick": T}` to check a frame and one `start_export` per `aspect`, waiting
for `done` between them. The window is the exact part of the 16:9 picture, never stretched.

| Wanted | Call |
|---|---|
| Own screen, 16:9 or not (for example 2560x1080) | `start_export {"from": A, "to": B, "width": 2560, "height": 1080}` with the `gameScreen` size from `get_screen` |
| Same size as the game window | `start_export {"from": A, "to": B, "resolution": "WINDOW"}` |
| YouTube 1080p, 60 fps | `start_export {"from": A, "to": B, "resolution": "FULL_HD_1080", "fps": 60}` |
| YouTube 4K | `start_export {"from": A, "to": B, "resolution": "UHD_2160"}` after the checks above |
| TikTok, Shorts, Reels | `start_export {"from": A, "to": B, "aspect": "VERTICAL", "resolution": "FULL_HD_1080", "fps": 30}` (1080x1920) |
| Instagram square | `start_export {"from": A, "to": B, "aspect": "SQUARE", "resolution": "FULL_HD_1080"}` |
| Instagram 4:5 | `start_export {"from": A, "to": B, "aspect": "PORTRAIT", "resolution": "FULL_HD_1080"}` (1080x1350) |
| Discord, or any file size limit | `start_export {"from": A, "to": B, "resolution": "HD_720", "fps": 30, "maxSizeMb": L}` with the limit L they give (a little under it) |
| Picture or wallpaper of their screen | `photo_setup {"format": "CUSTOM", "width": W, "height": H, "output": "PNG"}` then `photo_render` |
| Vertical or 4:5 picture | `photo_setup {"format": "PORTRAIT"}` (1080x1920) or `"FOUR_FIVE"` (1080x1350), then `photo_render` |
| Frames for a video editor | `start_export {"from": A, "to": B, "width": W, "height": H, "format": "png"}` |
| The sound alone (music under another edit, a podcast clip) | `start_export {"from": A, "to": B, "format": "wav"}` |
| A piece of a film exactly as it plays in the film (no fade at its own ends) | `start_export {"from": A, "to": B, "extractFades": false}` |

A `maxSizeMb` too small for the size, fps and length is refused with the least size that works: lower the size or
fps, or export a shorter part, and say so. Check before the full render, at the final shape:
`render_export_frame {"tick": T, "aspect": ...}` draws one frame at the real export size into the export folder
and returns a small copy to look at; `render_frame` gives at most 1280 a side and 1280x720 pixels in all, so ask
for the same ratio (`1280x720` for 16:9, `405x720` for 9:16, `1280x540` for 21:9, `720x720` for 1:1,
`576x720` for 4:5) at the first tick of each shot. Keep titles, subtitles and the subject inside the safe area: the
middle 90 % of each side, and for 9:16 phone videos away from the top 15 % and bottom 20 % where the apps draw
their buttons. After the export, `list_exports` gives the file and its size: say both. Never change the person's
screen or system settings to make a format.
