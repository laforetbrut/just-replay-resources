# Just Replay MCP tools

Generated from the mod's code: do not edit by hand.
148 tools. Each one lists what it may do, its description as the server gives it, and its
arguments (name, type, limits and default, description). Times are ticks (20 a second) unless said.

## Contents

- **Reading the mod and the replays**: `get_state`, `list_replays`, `get_project`, `list_markers`, `get_marker`
- **Seeing the replay**: `render_frame`, `list_entities`, `get_entity`, `get_entity_track`, `get_world`, `get_block`, `list_players`, `project_to_screen`
- **Playback and view**: `open_replay`, `close_replay`, `set_playback`, `seek`, `set_camera`
- **Cameras, cuts, speed, markers, project**: `edit_camera`, `edit_camera_keyframe`, `camera_preset`, `edit_cut`, `cut_on_beats`, `edit_speed`, `edit_marker`, `save_project`, `undo`, `redo`, `list_files`
- **Actors and recorded entities**: `edit_actor`, `edit_actor_keyframe`, `edit_actor_action`, `walk_actor`, `seat_actor`, `give_action_to_group`, `edit_entity`, `list_emotes`
- **Audio, effects, overlays and world settings**: `edit_audio_track`, `edit_audio_clip`, `set_audio_mix`, `edit_effect`, `set_effects`, `edit_overlay`, `set_world`
- **Generate**: `list_media_services`, `generate_media`
- **Sky and fog, block changes, volume keys, subtitles**: `set_world_mood`, `edit_block_change`, `set_volume_keys`, `edit_subtitle`, `import_script`
- **Scene effects and lights**: `edit_scene_fx`, `edit_light`
- **Studio**: `studio_objects`, `studio_edit`, `camera_view`
- **Comp**: `list_compositions`, `edit_composition`, `edit_comp_layer`, `edit_comp_effect`
- **Timeline**: `timeline_tracks`, `timeline_edit`
- **Project**: `replace_project`
- **Recordings**: `start_recording`, `stop_recording`, `save_instant_replay`, `rename_replay`, `delete_replay`
- **Exports**: `start_export`, `get_export_queue`, `cancel_queued_export`, `get_export`, `get_export_settings`, `render_export_frame`, `cancel_export`, `list_exports`, `delete_export`, `resume_export`, `discard_export`
- **Framing**: `get_framing`, `set_framing`
- **Import**: `import_replay`
- **Many answers in one call**: `ground_height`, `check_camera_path`, `render_frames`, `scene_state`
- **Film**: `check_film`, `contact_sheet`
- **Editor view**: `set_editor_view`, `set_workspace`
- **Music and sequences**: `detect_beats`, `start_sequence_export`, `get_sequence`, `cancel_sequence`
- **Playing the game (player driving)**: `drive_status`, `drive_move`, `drive_look`, `drive_jump`, `drive_action`, `drive_select`, `drive_inventory`, `drive_follow_path`, `drive_sequence`, `drive_stop`
- **Posing and animating**: `list_parts`, `set_pose_key`, `edit_pose_keys`, `set_pose_layer`, `set_part_rig`, `mirror_pose`, `solve_ik`, `list_animations`, `save_animation`, `apply_animation`, `save_emote`, `edit_emote`, `rename_emote`, `delete_emote`, `save_pose`, `apply_pose`
- **Anim**: `animate`, `check_animation`, `preview_pose`
- **Model**: `model_info`, `play_model_animation`, `key_model_bones`, `check_model_animation`
- **Lab**: `open_animation_lab`, `lab_render`, `lab_check`, `lab_save`, `close_animation_lab`
- **Batch**: `batch`
- **Storyboard and scripted scenes**: `get_shots`, `edit_shots`, `create_shots`, `export_film`, `render_preview`
- **Coverage**: `standard_shots`
- **Photo mode**: `get_photo`, `photo_setup`, `photo_render`, `live_photo`, `list_photo_presets`, `save_photo_preset`, `apply_photo_preset`, `photo_lights`
- **Screens and render limits**: `get_screen`

## Reading the mod and the replays

### `get_state` (Just Replay state)

*reads only*

What Just Replay is doing now: recording, instant replay buffer, the replay open for watching or editing (play head, length, speed), whether the editor is open, the video export in progress, the screen shown and the game version. Call it first.

No arguments.

### `list_replays` (Saved replays)

*reads only*

The saved replays, newest first, with their metadata: id, name, server or singleplayer, date, length, game and mod versions, size, whether they have an edit (project) and which one is open.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `query` | string |  | Keeps only the replays whose name, id or server contains this text (any case). |
| `limit` | integer | 1 to 500, default `50` | Most replays given. |
| `offset` | integer | 0 to 1000000, default `0` | Replays skipped first, to page through a long list. |

### `get_project` (Replay project)

*reads only*

The edit of a replay: cameras and their keyframes, cuts, actors, actor actions, audio tracks and clips, effects, overlays, world settings, speed changes and entity edits, with field names as in project.json. Summary by default (keyframe lists shortened to their count and first and last tick); detail=full gives everything. Pick sections to keep the answer short. detail=raw gives the whole project.json as it is stored (sections ignored), the form replace_project takes back.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `replay` | string |  | Id of a saved replay (the 'id' field of list_replays). Leave it out for the replay open in the game. |
| `sections` | array, each one of `overview`, `cameras`, `cuts`, `actors`, `actions`, `audio`, `effects`, `overlays`, `world`, `speed`, `entities` |  | Sections to give, all of them when left out. |
| `detail` | one of `summary`, `full`, `raw` | default `"summary"` | summary, full, or raw for project.json as stored. |

### `list_markers` (Markers)

*reads only*

The markers of a replay, in time order, with their notes: moments (INSTANT), stretches of time (RANGE), spots of the world (POINT) and entities (ENTITY). A note often says what the player wants done there.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `replay` | string |  | Id of a saved replay (the 'id' field of list_replays). Leave it out for the replay open in the game. |
| `type` | one of `INSTANT`, `RANGE`, `POINT`, `ENTITY` |  | Keeps only the markers of this type. |
| `query` | string |  | Keeps only the markers whose name or note contains this text (any case). |

### `get_marker` (Marker)

*reads only*

One marker of a replay by its id (from list_markers): name, full note, type, times, colour, the spot or entity it is pinned to, and the ids of the markers before and after it.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `id` | string | required | Id of the marker. |
| `replay` | string |  | Id of a saved replay (the 'id' field of list_replays). Leave it out for the replay open in the game. |

## Seeing the replay

### `render_frame` (Render a frame)

*reads only*

Draws the frame of a tick of the open replay and returns it as a picture (JPEG by default, PNG for exact pixels) with the camera it was drawn from. By default it is a clean video frame, rendered the way the video export renders it (effects, letterbox, overlays, no editor), from the project's camera path when it has one, else from the current view; ui=true gives the window as the player sees it instead, editor and HUD included. At most 1280 pixels a side and 1280x720 pixels in all; a bigger size is scaled down. Takes about a second, longer while chunks load.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |
| `camera` | one of `auto`, `project`, `current`, `free` |  | auto: for a video frame the project's camera when it has one, else the current view; for ui=true the current view. project: the camera the film shows at that tick (the storyboard shot's camera, else the cut track or the selected camera). current: the view the window shows now. free: the camera given by x, y, z, yaw, pitch, roll and fov (chosen by itself when x, y and z are given). |
| `x` | number | -30000000 to 30000000 | Eye X of a free camera. |
| `y` | number | -30000000 to 30000000 | Eye Y of a free camera. |
| `z` | number | -30000000 to 30000000 | Eye Z of a free camera. |
| `yaw` | number | -3600 to 3600 | Yaw of a free camera in degrees: 0 looks south (+Z), 90 west (-X), 180 north, -90 east. |
| `pitch` | number | -90 to 90 | Pitch of a free camera in degrees: positive looks down, 90 straight down. |
| `roll` | number | -180 to 180 | Roll of a free camera in degrees. |
| `fov` | number | 1 to 170 | Vertical field of view of a free camera in degrees (the game's setting when left out). |
| `width` | integer | 1 to 100000 | Width in pixels (64 to 1280). Left out, it follows the window's shape from the height, or is 640 when both are left out. |
| `height` | integer | 1 to 100000 | Height in pixels (64 to 1280). Left out, it follows the window's shape. |
| `format` | one of `jpeg`, `png` | default `"jpeg"` | jpeg (small) or png (exact). |
| `quality` | integer | 1 to 100, default `80` | JPEG quality, 1 to 100. |
| `effects` | string |  | Whose camera effects (exposure, grade, depth of field...) a video frame wears, on top of the global ones: cut (the camera the film shows at that tick, the default, whatever camera draws the frame), none (global effects only), or the id or exact name of a camera of the project. Not for ui=true. |
| `ui` | boolean | default `false` | true: the window as the player sees it, editor and HUD included, drawn at window size then scaled. false: a clean video frame like the export. |
| `warmup` | integer | 0 to 1200 | Frames drawn at least before the capture, then it waits for the chunks around the camera to be built (at most 1200 frames). 0 captures at once without waiting. Left out: 10 frames then the chunks; true is the same, false is 0. The result's warmup says how many frames it took and whether the world was ready. |

### `list_entities` (Entities at a tick)

*reads only*

The entities of the replay world at a tick: id, ref, UUID, type, name, recorded entity or editor actor, position, rotation, velocity (blocks per second), health, equipment (vanilla slots, then the slots of Curios, Accessories and Trinkets as curios:<slot>, accessories:<slot>, trinkets:<group>/<slot>), vehicle and passengers. Filters: types, source, a name, a sphere around a point, a marker or an entity. Nearest first around a centre, by id otherwise; one page at a time (nextOffset gives the next one).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |
| `types` | array of string | 0 to 32 items | Types to keep: full ids (minecraft:pig), names without namespace (pig) or whole mods (create:*). |
| `source` | one of `recorded`, `actor` |  | recorded: entities of the recording only; actor: actors added in the editor only. |
| `query` | string |  | Keeps the entities whose name, custom name or type contains this text (any case). |
| `x` | number | -30000000 to 30000000 | X of the centre of the sphere to look in (with y and z). |
| `y` | number | -30000000 to 30000000 | Y of the centre. |
| `z` | number | -30000000 to 30000000 | Z of the centre. |
| `marker` | string |  | Id of a marker to look around: a POINT marker's spot or an ENTITY marker's entity. |
| `near` | string |  | Ref, UUID or id of an entity to look around. |
| `radius` | number | 0 to 4096 | Radius of the sphere in blocks (32 when a centre is given). |
| `limit` | integer | 1 to 200, default `50` | Most entities given. |
| `offset` | integer | 0 to 1000000, default `0` | Entities skipped first, to page through a long list. |
| `detail` | one of `summary`, `full` | default `"summary"` | summary or full (adds size, eye position, pose, custom name, item names; at most 50 entities a page). |

### `get_entity` (Entity)

*reads only*

Everything about one entity at a tick: position, eye, rotation, velocity, size, pose, health, equipment with item names, what it rides and what rides it, and the markers pinned to it.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `id` | string | required | Ref, UUID or id of the entity, as list_entities gives them (actor:<id> for an actor, recorder for the recording player). |
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |

### `get_entity_track` (Entity path)

*reads only*

Where one entity is over a stretch of the replay, sampled at regular ticks: compact rows [tick, x, y, z, yaw, pitch], with the distance travelled, the top speed and the box it moved in. A call gives at most 500 samples over at most 10 minutes (12000 ticks): a longer stretch comes in pages, the answer then giving nextFrom (call again with from=nextFrom, same to and step) and requestedTo.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `id` | string | required | Ref, UUID or id of the entity (prefer the ref or UUID: an actor's id changes when it is rebuilt). |
| `from` | integer | 0 to 100000000 | First tick (the play head minus 5 seconds when left out). |
| `to` | integer | 0 to 100000000 | Last tick (5 seconds after from when left out). |
| `step` | integer | 1 to 12000 | Ticks between samples; when left out the stretch is cut into 'samples' samples. |
| `samples` | integer | 2 to 500, default `100` | Number of samples when no step is given. |

### `get_world` (World and time)

*reads only*

The replay's clock (length, play head, speed, paused) and the world at a tick: dimension, time of day as shown and as recorded, weather, difficulty, counts of entities, players and chunks, the project's time and weather settings, and the camera the window shows.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |

### `get_block` (Block)

*reads only*

The block at a position at a tick: id, state properties, fluid, block entity, biome and light (as the game computed it, it may lag right after a jump), or that its chunk is not loaded.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `x` | integer | required, -30000000 to 30000000 | X of the block (east is +X). |
| `y` | integer | required, -4096 to 4096 | Y of the block (height). |
| `z` | integer | required, -30000000 to 30000000 | Z of the block (south is +Z). |
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |

### `list_players` (Players)

*reads only*

The players of the replay at a tick: who recorded it, the players present in the world with their position, and the tab list (name, game mode, latency).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |
| `limit` | integer | 1 to 200, default `100` | Most players of each list given. |

### `project_to_screen` (Project to the frame)

*reads only*

Where points of the world, markers and entities fall on a frame drawn by render_frame with the same tick, camera, size and ui arguments: pixel x from the left and y from the top, depth in front of the camera, whether it is in front and on the picture, whether a block hides it (occluded, with the first block in the way as blockedBy) and visible = on the picture and not occluded. Blocks one sees through (glass, leaves, plants) and water do not hide. An entity gives its centre, feet and head.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `points` | array of array of number | 0 to 64 items | Points of the world, each [x, y, z]. |
| `markers` | array of string | 0 to 64 items | Ids of markers with a place (POINT, ENTITY), or 'all' for every one. |
| `entities` | array of string | 0 to 64 items | Refs, UUIDs or ids of entities. |
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |
| `camera` | one of `auto`, `project`, `current`, `free` |  | auto: for a video frame the project's camera when it has one, else the current view; for ui=true the current view. project: the camera the film shows at that tick (the storyboard shot's camera, else the cut track or the selected camera). current: the view the window shows now. free: the camera given by x, y, z, yaw, pitch, roll and fov (chosen by itself when x, y and z are given). |
| `x` | number | -30000000 to 30000000 | Eye X of a free camera. |
| `y` | number | -30000000 to 30000000 | Eye Y of a free camera. |
| `z` | number | -30000000 to 30000000 | Eye Z of a free camera. |
| `yaw` | number | -3600 to 3600 | Yaw of a free camera in degrees: 0 looks south (+Z), 90 west (-X), 180 north, -90 east. |
| `pitch` | number | -90 to 90 | Pitch of a free camera in degrees: positive looks down, 90 straight down. |
| `roll` | number | -180 to 180 | Roll of a free camera in degrees. |
| `fov` | number | 1 to 170 | Vertical field of view of a free camera in degrees (the game's setting when left out). |
| `width` | integer | 1 to 100000 | Width of the frame in pixels, any size (an export's 1920 too: unlike render_frame it is not scaled down). Left out, it follows the window's shape from the height, or is 640 when both are left out. |
| `height` | integer | 1 to 100000 | Height of the frame in pixels, any size. Left out, it follows the window's shape. |
| `ui` | boolean | default `false` | The frame shows the window (render_frame ui=true). |

## Playback and view

### `open_replay` (Open a replay)

*changes things (refused when `readOnly` is on)*

Opens a saved replay for watching and editing, as the replay list does, and waits until its world is shown (a few seconds, longer for a long replay). A replay already open is closed first, its edit saved. Refused while the player is in a world of their own (they leave it first), during a recording or an export. When the replay was recorded with other mods, the game asks the player first and the answer says so; force: true opens it without asking and lists the differences in modsChanged.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `replay` | string | required | Id of the saved replay (the 'id' field of list_replays). |
| `wait` | boolean | default `true` | Wait until the replay is shown; false answers as soon as it starts loading. |
| `force` | boolean | default `false` | Open a replay recorded with other mods without asking the player (the differences come back in modsChanged). A mods warning already on screen is dismissed. |

### `close_replay` (Close the replay)

*changes things (refused when `readOnly` is on)*

Closes the open replay and goes back to the title screen, as leaving it from the pause menu does; its edit is saved first. Refused while a video export runs (cancel_export stops it) and while the replay's resource packs are still loading, just after it opened.

No arguments.

### `set_playback` (Play, pause, speed)

*changes things (refused when `readOnly` is on)*

Plays or pauses the open replay and sets its speed (one of the steps of the speed keys: 0.1, 0.25, 0.5, 1, 2, 4 or 8). 'until' plays from the play head and pauses on that tick, the world moving on the way. The speed changes of the edit (edit_speed) apply on top while playing.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `playing` | boolean |  | true plays, false pauses. |
| `speed` | number | 0.1 to 8 | Playback speed, 1 is real time. |
| `until` | integer | 0 to 100000000 | Plays from the play head and pauses on this tick. |

### `seek` (Move the play head)

*changes things (refused when `readOnly` is on)*

Moves the play head of the open replay to a tick, a time, a marker (its start) or by some ticks, as the timeline does; it stays paused or playing. Give exactly one of tick, time, marker and by. tick 0 goes back to the start without reopening the replay.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to go to (20 per second). |
| `time` | string |  | Time to go to, such as 1:02.5, 62.5 (seconds) or 1:00:02. |
| `marker` | string |  | Id of a marker (list_markers gives them), or its exact name when no other marker has it. |
| `by` | integer | -100000000 to 100000000 | Ticks to move from the play head, negative to go back. |

### `set_camera` (Place the view)

*changes things (refused when `readOnly` is on)*

Sets what the window shows in the open replay. view=free puts the free camera at an eye position with angles, roll and field of view (fields left out keep the current view; lookAt or lookAtEntity aim it); view=path lets the project's camera path drive the view, as the camera path key does; view=entity views through an entity, as spectating does. The free camera's roll and field of view hold until the path or an entity takes over the view, or the replay closes. Nothing is added to the edit: edit_camera_keyframe does that.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `view` | one of `free`, `path`, `entity` |  | free, path or entity. free when x, y, z, angles or lookAt are given. |
| `entity` | string |  | view=entity: the entity to view through (list_entities gives the ids). |
| `x` | number | -30000000 to 30000000 | Eye X of the free camera. |
| `y` | number | -30000000 to 30000000 | Eye Y of the free camera. |
| `z` | number | -30000000 to 30000000 | Eye Z of the free camera. |
| `yaw` | number | -3600 to 3600 | Yaw in degrees: 0 looks south (+Z), 90 west (-X), 180 north, -90 east. |
| `pitch` | number | -90 to 90 | Pitch in degrees: positive looks down, 90 straight down. |
| `roll` | number | -180 to 180 | Roll in degrees. |
| `fov` | number | 1 to 170 | Vertical field of view in degrees. |
| `lookAt` | array of number | 3 to 3 items | Aims the camera at this point [x, y, z] (replaces yaw and pitch). |
| `lookAtEntity` | string |  | Aims the camera at the eyes of this entity (replaces yaw and pitch). |

## Cameras, cuts, speed, markers, project

### `edit_camera` (Edit a camera)

*changes things (refused when `readOnly` is on)*

Adds, changes, removes or selects a camera of the edit. PATH cameras follow their keyframes (edit_camera_keyframe), STATIC cameras hold one placement (x, y, z of the eye with yaw and pitch, or the current view), FOLLOW cameras track an entity from an offset. The selected camera is the one edited and exported when the edit has no cuts. Removing a camera removes its cuts and the effects bound to it; the edit keeps at least one camera.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove`, `select` | required | add, update, remove or select. |
| `camera` | string |  | update, remove, select: id or exact name of the camera. |
| `type` | one of `PATH`, `STATIC`, `FOLLOW` |  | add: PATH (default), STATIC or FOLLOW. A camera keeps its type. |
| `name` | string |  | Name of the camera. |
| `curve` | one of `CATMULL_ROM`, `BEZIER`, `LINEAR` |  | PATH: CATMULL_ROM goes through every keyframe, BEZIER is rounder, LINEAR draws straight lines. |
| `timing` | one of `CONSTANT_SPEED`, `KEYFRAMES` |  | PATH: CONSTANT_SPEED moves evenly from the first keyframe to the last, KEYFRAMES reaches each keyframe at its tick. |
| `ease` | boolean |  | PATH with CONSTANT_SPEED: starts and stops gently. |
| `roll` | number | -180 to 180 | STATIC and FOLLOW: roll in degrees (a PATH camera takes it from its keyframes). |
| `fov` | number | 10 to 150 | STATIC and FOLLOW: vertical field of view in degrees, 10 to 150. |
| `followMode` | one of `BEHIND`, `SIDE`, `FRONT`, `ORBIT`, `MOUNTED`, `POINTS` |  | FOLLOW: BEHIND, SIDE, FRONT, ORBIT around the target, MOUNTED: fixed to the target, turning and leaning with it, or POINTS: from point to point around it (edit_camera_keyframe). |
| `distance` | number | 0.5 to 256 | FOLLOW: horizontal distance from the target in blocks. |
| `height` | number | -64 to 128 | FOLLOW: height above the target's eyes in blocks. |
| `orbitSpeed` | number | -360 to 360 | FOLLOW with ORBIT: degrees per second, negative turns the other way. |
| `smoothing` | number | 0 to 5 | FOLLOW: smoothing time in seconds, 0 for a rigid follow; with POINTS only the turns, 0.5 at most. |
| `angle` | number | -360 to 360 | FOLLOW: degrees around the target from the place of the mode, not used by MOUNTED. |
| `offsetForward` | number | -64 to 64 | FOLLOW with MOUNTED: blocks ahead of the target's feet, negative behind. |
| `offsetUp` | number | -64 to 64 | FOLLOW with MOUNTED: blocks above the target's feet. |
| `offsetRight` | number | -64 to 64 | FOLLOW with MOUNTED: blocks to the right of the target, negative left. |
| `lookYaw` | number | -180 to 180 | FOLLOW with MOUNTED: degrees the look turns to the right of the target's nose, 180 looks back. |
| `lookPitch` | number | -90 to 90 | FOLLOW with MOUNTED: degrees the look points down. |
| `bank` | number | 0 to 1 | FOLLOW with MOUNTED: share of the target's lean the camera takes, 0 keeps the horizon level. |
| `frame` | one of `HEADING`, `ATTITUDE` |  | FOLLOW with POINTS: HEADING turns the points with the target and keeps the horizon level, ATTITUDE pitches and leans with it too. |
| `aimForward` | number | -64 to 64 | FOLLOW with POINTS: point looked at, blocks ahead of the target's feet. |
| `aimUp` | number | -64 to 64 | FOLLOW with POINTS: point looked at, blocks above the target's feet. |
| `aimRight` | number | -64 to 64 | FOLLOW with POINTS: point looked at, blocks to the right of the target. |
| `clearance` | number | 0 to 64 | FOLLOW with POINTS: least height above the ground in blocks, 0 for none. |
| `handheld` | one of `off`, `steady`, `handheld`, `walking`, `running` |  | Handheld feel: off, steady, handheld, walking or running (sets shake and shakeSpeed; shake or shakeSpeed given too win). |
| `shake` | number | 0 to 1 | Handheld shake, 0 (off) to 1. |
| `shakeSpeed` | number | 0.1 to 8 | Shake frequency, 1 is a calm handheld feel. |
| `x` | number | -30000000 to 30000000 | STATIC: eye X of the placement. |
| `y` | number | -30000000 to 30000000 | STATIC: eye Y of the placement. |
| `z` | number | -30000000 to 30000000 | STATIC: eye Z of the placement. |
| `yaw` | number | -3600 to 3600 | STATIC: yaw in degrees, 0 looks south (+Z). |
| `pitch` | number | -90 to 90 | STATIC: pitch in degrees, positive looks down. |
| `fromView` | boolean |  | STATIC: placed at the current view (the default of a new STATIC camera). PATH, add only: a first keyframe at the play head from the current view. |
| `target` | string |  | FOLLOW: the entity to follow (list_entities gives the ids; an actor is also actor:<id>). |
| `lookAt` | string |  | STATIC and PATH: an entity the camera keeps aimed at, or an empty string for none. |
| `focusOn` | string |  | Automatic focus: a depth of field bound to this camera keeps the entity's eyes sharp as it moves (an actor is also actor:<id>); an empty string stops it. |
| `select` | boolean | default `true` | add: makes it the selected camera. |

### `edit_camera_keyframe` (Edit a camera keyframe)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a keyframe of a PATH camera (the selected camera when 'camera' is left out). A keyframe holds the eye position, yaw, pitch, roll and field of view at a tick; a new one takes the current view for what is left out (set_camera places the view first, render_frame previews it), and replaces a keyframe already at its tick, as the editor's keyframe button does. x, y and z are the eye, as in render_frame; project.json stores the feet, 1.62 lower. A FOLLOW camera in POINTS mode takes right, up and forward in their place (blocks from the target's feet, always aimed at it) with move, turns and drift.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove` | required | add, update or remove. |
| `camera` | string |  | Id or exact name of a PATH or POINTS camera; the selected camera when left out. |
| `tick` | integer | 0 to 100000000 | Tick of the keyframe; add: the play head when left out. |
| `newTick` | integer | 0 to 100000000 | update: moves the keyframe to this tick. |
| `x` | number | -30000000 to 30000000 | Eye X of the keyframe. |
| `y` | number | -30000000 to 30000000 | Eye Y of the keyframe. |
| `z` | number | -30000000 to 30000000 | Eye Z of the keyframe. |
| `right` | number | -256 to 256 | POINTS: blocks to the right of the target, negative left. |
| `up` | number | -256 to 256 | POINTS: blocks above the target's feet. |
| `forward` | number | -256 to 256 | POINTS: blocks ahead of the target, negative behind. |
| `move` | one of `CUT`, `LINEAR`, `EASE`, `WHIP` |  | POINTS: how the camera comes to this point: CUT, LINEAR, EASE (default) or WHIP, a fast move that arrives on the tick. Moves turn around the target. |
| `turns` | integer | -20 to 20 | POINTS: full turns around the target added to the move, negative the other way. |
| `drift` | number | -360 to 360 | POINTS: degrees turned around the target while the camera stays here, before a CUT or a WHIP. |
| `yaw` | number | -3600 to 3600 | Yaw in degrees: 0 looks south (+Z), 90 west (-X), 180 north, -90 east. |
| `pitch` | number | -90 to 90 | Pitch in degrees, positive looks down. |
| `roll` | number | -180 to 180 | Roll in degrees (0 for a new keyframe). |
| `fov` | number | 10 to 150 | Vertical field of view in degrees, 10 to 150 (the current view's for a new keyframe). |
| `lookAt` | array of number | 3 to 3 items | Aims the keyframe at this point [x, y, z] (replaces yaw and pitch). |
| `handleOut` | array of number | 3 to 3 items | Curve handle towards the next keyframe, as an offset [dx, dy, dz] in blocks from the keyframe (up to 256 long). Handles shape the CATMULL_ROM curve only. A keyframe without handles follows the automatic curve; its first handle edit starts from it. |
| `handleIn` | array of number | 3 to 3 items | Curve handle towards the previous keyframe, offset in blocks. Linked handles stay opposite: the other one turns and keeps its length. |
| `handleBroken` | boolean |  | true lets the two handles point their own ways; false links them again (the in handle turns opposite to the out handle). |
| `handleAuto` | boolean |  | true removes the handles: the keyframe follows the automatic curve again. |
| `snap` | one of `beat`, `bar` |  | add, update: Snaps the tick to the nearest beat (beat: downbeats and beats) or bar (bar: downbeats only) of the beat grids made by detect_beats. update without newTick snaps the keyframe where it is. |

### `camera_preset` (Add a camera preset)

*changes things (refused when `readOnly` is on)*

Adds a new PATH camera holding a ready-made move from the current view and selects it: ORBIT (turns around the subject), CRANE (rises while aiming at it), TRAVELLING (slides sideways without turning), DOLLY_ZOOM (the Vertigo effect: moves toward or away from the subject while the field of view keeps it the same size) or ESTABLISHING (wide and high, pushing in to the subject). FOUR_CORNERS makes a FOLLOW camera that cycles on the beats between four points behind 'target' (top right, bottom right, bottom left, top left), as ordinary points edit_camera_keyframe changes. Vehicle shots aim a new camera at 'target' from where it is, its heading and its recorded path: CHASE (a lag-free follow behind and above, farther the faster it goes), FLYBY (a fixed camera beside the way the target takes, panning as it passes close), COCKPIT (mounted at its front looking forward, leaning with it), LAUNCH (points that start low beside it and pull back below it as it rises) and SURFACE_TO_ORBIT (points that keep it framed while the distance grows by the same ratio each moment, from a few blocks to thousands, over a long climb).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `preset` | one of `ORBIT`, `CRANE`, `TRAVELLING`, `DOLLY_ZOOM`, `ESTABLISHING`, `FOUR_CORNERS`, `CHASE`, `FLYBY`, `COCKPIT`, `LAUNCH`, `SURFACE_TO_ORBIT` | required | The move. |
| `subject` | array of number | 3 to 3 items | Point [x, y, z] the move is built around (eye level of an actor); the point 8 blocks in front of the view when left out. |
| `tick` | integer | 0 to 100000000 | First tick of the move; the play head when left out. |
| `duration` | integer | 1 to 72000 | Length of the move in ticks (100 when left out; vehicle shots 200, SURFACE_TO_ORBIT 1200). |
| `degrees` | number | -720 to 720 | ORBIT: degrees turned, negative the other way (180). |
| `radius` | number | 0 to 256 | ORBIT: radius in blocks (the current distance). |
| `height` | number | -256 to 256 | ORBIT: eye height above the subject; CRANE: blocks risen (4); ESTABLISHING: start height above the subject; CHASE: blocks above the eyes (1.5); FLYBY: blocks above the way (1); COCKPIT: eye height above the feet (the target's height minus 0.2). |
| `distance` | number | -256 to 256 | TRAVELLING: blocks to the right, negative left (6); DOLLY_ZOOM: blocks toward the subject, negative away (half the distance); ESTABLISHING: start distance; FOUR_CORNERS: blocks behind the target (5); CHASE: blocks behind (from its speed); FLYBY: blocks beside the way (6); LAUNCH: last distance (24); SURFACE_TO_ORBIT: first distance (6). |
| `endDistance` | number | 1 to 20000 | SURFACE_TO_ORBIT: last distance in blocks (from the climb, at least 40 times the first). |
| `forward` | number | -64 to 64 | COCKPIT: blocks ahead of the feet (0.6). |
| `side` | number | -1 to 1 | FLYBY: 1 stands to the right of the way, -1 to its left. |
| `pass` | number | 0.05 to 0.95 | FLYBY: share of the shot after which the target passes the camera (0.5). |
| `target` | string |  | FOUR_CORNERS and vehicle shots: the entity filmed (list_entities gives the ids). |
| `width` | number | 0 to 256 | FOUR_CORNERS: blocks between the left and right corners (5). |
| `low` | number | -64 to 64 | FOUR_CORNERS: height of the low corners above the target's feet (0.4). |
| `high` | number | -64 to 64 | FOUR_CORNERS: height of the high corners (3.5). |
| `beats` | integer | 1 to 64 | FOUR_CORNERS: beats on each corner (2). |
| `move` | one of `CUT`, `LINEAR`, `EASE`, `WHIP` |  | FOUR_CORNERS: from corner to corner, CUT by default. |
| `drift` | number | -90 to 90 | FOUR_CORNERS: degrees turned around the target on each corner, with CUT or WHIP (8). |
| `bpm` | number | 0 to 400 | FOUR_CORNERS: sets the tempo of the edit, used in place of the beats of the music; 0 removes it. |
| `firstBeat` | integer | 0 to 100000000 | FOUR_CORNERS with bpm: tick of the first beat of a bar. |

### `edit_cut` (Edit a camera cut)

*changes things (refused when `readOnly` is on)*

Edits the cut track, which says which camera is live from which tick. add makes a camera live from a tick (the play head when left out), with a blend of the camera move and a picture transition; update and remove act on the cut at 'tick'; end sets where the cut track ends (left out: with the replay). A video export covers the cut track when there is one.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove`, `end` | required | add, update, remove or end. |
| `tick` | integer | 0 to 100000000 | Tick of the cut; add: the play head when left out. end: last tick of the track. |
| `newTick` | integer | 0 to 100000000 | update: moves the cut to this tick. |
| `camera` | string |  | add, update: id or exact name of the camera made live. |
| `blend` | integer | 0 to 200 | Ticks over which the camera move blends into the new camera, 0 for a hard cut. |
| `transition` | one of `CUT`, `DISSOLVE`, `FADE_BLACK`, `FADE_WHITE`, `WIPE`, `SLIDE`, `ZOOM_BLUR`, `IRIS` |  | Picture transition from the cut: CUT, DISSOLVE, FADE_BLACK, FADE_WHITE, WIPE, SLIDE, ZOOM_BLUR, IRIS. |
| `transitionTicks` | integer | 0 to 200 | Length of the transition in ticks, 0 for a hard cut (CUT). |
| `transitionDir` | one of `LEFT`, `RIGHT`, `UP`, `DOWN` |  | Direction of a WIPE or SLIDE. |
| `transitionCurve` | one of `LINEAR`, `EASE_IN`, `EASE_OUT`, `EASE_IN_OUT` |  | Shape of the transition's progress. |
| `transitionSoftness` | number | 0 to 0.5 | Width of the soft edge of a WIPE or IRIS, in parts of the picture (default 0.08). |
| `transitionColor` | string |  | Colour a FADE_BLACK or FADE_WHITE passes through. |
| `transitionPreset` | one of `cut`, `fade`, `dissolve`, `flash`, `wipe_left`, `wipe_right`, `slide`, `zoom`, `iris`, `soft_wipe`, `whip` |  | Sets the transition, its length, direction, curve and softness from a preset first; the other fields given then change it. |
| `snap` | one of `beat`, `bar` |  | add, update: Snaps the tick to the nearest beat (beat: downbeats and beats) or bar (bar: downbeats only) of the beat grids made by detect_beats. update without newTick snaps the cut where it is. |

### `cut_on_beats` (Cut on the beats)

*changes things (refused when `readOnly` is on)*

Cuts between cameras on every few beats over a range, going round the list: the first beat goes to the first camera, the next cut to the second, and so on. The cuts already in the range are replaced, those before and after stay. The beats are those of the music (detect_beats) or of the tempo set by hand; without any, a beat lasts 10 ticks.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `cameras` | array of string | required, 0 to 64 items | Ids or exact names of the cameras, in the order they come (at least two). |
| `from` | integer | 0 to 100000000 | First tick of the range (the play head when left out). |
| `to` | integer | 0 to 100000000 | Last tick of the range (the end of the replay when left out). |
| `every` | integer | 1 to 64 | Beats between cuts (4). |
| `blend` | integer | 0 to 200 | Ticks over which each camera move blends into the next, 0 for hard cuts. |
| `transitionPreset` | one of `cut`, `fade`, `dissolve`, `flash`, `wipe_left`, `wipe_right`, `slide`, `zoom`, `iris`, `soft_wipe`, `whip` |  | Picture transition given to every cut. |

### `edit_speed` (Edit the speed track)

*changes things (refused when `readOnly` is on)*

Edits the speed changes of previews and exported videos: speed keys (from a tick the replay runs at a speed, ramping smoothly to the next key with ramp=true), timelapses (a stretch played in some seconds of video), freezes (the picture stops for some seconds) and the speeds at which game sounds are heard. ramp lays a ramp with a key on every few beats of a range, from one speed to another; slowmo_on_beat slows the replay down just before every few beats and snaps back to normal speed on the beat. clear removes them all.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `set_key`, `remove_key`, `add_timelapse`, `remove_timelapse`, `add_freeze`, `remove_freeze`, `set_sounds`, `ramp`, `slowmo_on_beat`, `clear` | required | set_key, remove_key, add_timelapse, remove_timelapse, add_freeze, remove_freeze, set_sounds, ramp, slowmo_on_beat or clear. |
| `tick` | integer | 0 to 100000000 | set_key, add_freeze: tick (the play head when left out). remove_key, remove_freeze: tick of the key or freeze. |
| `speed` | number | 0.10000000149011612 to 8 | set_key: speed from the tick, 0.1 to 8. ramp: speed at the first beat (1). slowmo_on_beat: speed of the slow motion (0.25). |
| `toSpeed` | number | 0.10000000149011612 to 8 | ramp: speed at the last beat. slowmo_on_beat: speed it snaps back to (1). |
| `ramp` | boolean |  | set_key: changes smoothly to the next key. |
| `snap` | one of `beat`, `bar` |  | set_key: Snaps the tick to the nearest beat (beat: downbeats and beats) or bar (bar: downbeats only) of the beat grids made by detect_beats. |
| `from` | integer | 0 to 100000000 | add_timelapse, remove_timelapse: first tick of the timelapse. ramp, slowmo_on_beat: first tick of the range (the play head when left out). |
| `to` | integer | 0 to 100000000 | add_timelapse: last tick of the timelapse. ramp, slowmo_on_beat: last tick of the range (the end of the replay when left out). |
| `every` | integer | 1 to 64 | ramp, slowmo_on_beat: beats between keys (1 for a ramp, 4 for slow motion). |
| `lead` | integer | 2 to 200 | slowmo_on_beat: ticks of slow motion before each beat (8). |
| `seconds` | number | 0.05 to 600 | add_timelapse: seconds of video it lasts (5 when left out). add_freeze: seconds the picture holds (2 when left out). |
| `orbit` | number | -720 to 720 | add_freeze: bullet time, degrees the camera turns around its target (or the point 4 blocks ahead) while the picture holds; 360 comes back to the start. 0 when left out. |
| `push` | number | -50 to 50 | add_freeze: bullet time, blocks the camera moves toward that point while the picture holds (negative: away). 0 when left out. |
| `soundMin` | number | 0.10000000149011612 to 8 | set_sounds: slowest speed at which game sounds play. |
| `soundMax` | number | 0.10000000149011612 to 8 | set_sounds: fastest speed at which game sounds play. |

### `edit_marker` (Edit a marker)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a marker of the open replay, as the Markers tab does: a moment (INSTANT), a stretch of time (RANGE, with 'end'), a spot of the world (POINT, x y z) or an entity (ENTITY), with a name, a colour and a note for whoever edits next. The type follows the fields when left out. Markers the player placed are edited the same way: change them only when asked.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove` | required | add, update or remove. |
| `marker` | string |  | update, remove: id of the marker (list_markers gives them), or its exact name. |
| `type` | one of `INSTANT`, `RANGE`, `POINT`, `ENTITY` |  | INSTANT, RANGE, POINT or ENTITY. |
| `name` | string |  | Name shown on the timeline (128 characters at most). |
| `note` | string |  | Note for whoever edits the replay next (2000 characters at most). |
| `tick` | integer | 0 to 100000000 | First tick; add: the play head when left out. |
| `end` | integer | -1 to 100000000 | Last tick of a stretch; -1 makes it a single moment again. |
| `x` | number | -30000000 to 30000000 | POINT: X of the spot. |
| `y` | number | -30000000 to 30000000 | POINT: Y of the spot. |
| `z` | number | -30000000 to 30000000 | POINT: Z of the spot. |
| `dimension` | string |  | POINT: dimension of the spot, the one shown when left out. |
| `entity` | string |  | ENTITY: the entity (list_entities gives the ids), actor:<id> for an actor, or recorder for the recording player. |
| `color` | string |  | Colour: gold, orange, red, pink, purple, blue, aqua, green, white, or #RRGGBB. |

### `save_project` (Save the edit)

*changes things (refused when `readOnly` is on)*

Writes the edit of the open replay to its project.json. Every change made in the editor or over MCP is already saved when it is made, as the editor does; this writes it once more and says what the edit holds.

No arguments.

### `undo` (Undo)

*changes things (refused when `readOnly` is on)*

Takes back the last changes of the edit, as Ctrl+Z in the editor does. The history is the editor's, shared with the player: it holds the last 100 changes made since the replay opened, by hand or over MCP, and is lost when the replay closes.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `steps` | integer | 1 to 50, default `1` | How many changes to take back. |

### `redo` (Redo)

*changes things (refused when `readOnly` is on)*

Applies again the changes undo took back, as Ctrl+Y in the editor does; a new change empties it.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `steps` | integer | 1 to 50, default `1` | How many changes to apply again. |

### `list_files` (Files for the edit)

*reads only*

The files the edit can use, from the justreplay folders of the game: skins (PNG skins of player actors), models (Blockbench models of model actors, with their animations), audio (music and sounds for audio clips), images (picture overlays) and luts (LUT filters). Names are given as the edit stores them; the player adds files by dropping them in those folders.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `kind` | one of `skins`, `models`, `audio`, `images`, `luts` |  | Only this kind of file; all of them when left out. |
| `from` | integer | 0 to 2147483647, default `0` | Index of the first file of each kind (paging: the nextFrom of the last answer). |
| `limit` | integer | 1 to 500, default `100` | Files per kind at most. |

## Actors and recorded entities

### `edit_actor` (Edit an actor)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes an actor of the edit: a player wearing a skin (an account's or a PNG of the skins folder), a Blockbench model, an object (type object: the item or block of mainHand on its own, turning at 'spin', for a thrown bucket or a floating sword), or any entity type such as minecraft:zombie. A new actor stands at x, y, z (its feet) from 'tick', or where the view looks when no position is given, facing the camera. Skin changes over time: add_skin_change and remove_skin_change. Appearing and leaving over time: add_visibility_key (visible true or false from 'tick', with an effect over 'duration' ticks: an appearance plays from the tick, a disappearance ends at it) and remove_visibility_key; 'visible' holds before the first key. 'appearsAt' and 'leavesAt' bound the ticks the actor is in the film at all (an actor added for a later shot stays out of the earlier ones). Items over time: add_equipment_change (slot, item, sound) and remove_equipment_change; the slot fields hold before a slot's first change. Keyframes and actions have their own tools.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove`, `add_skin_change`, `remove_skin_change`, `add_visibility_key`, `remove_visibility_key`, `add_equipment_change`, `remove_equipment_change` | required | add, update, remove, add_skin_change, remove_skin_change, add_visibility_key, remove_visibility_key, add_equipment_change or remove_equipment_change. |
| `actor` | string |  | Id or exact name of the actor (all actions but add). |
| `type` | string |  | player (default), model, object (an item or block on its own, from mainHand), or an entity type id such as minecraft:zombie. |
| `name` | string |  | Player actors: the account whose skin they wear when no skin file is set. Other actors: the name shown above them. |
| `visible` | boolean |  | false hides the actor from the replay and the videos. |
| `appearsAt` | integer | 0 to 100000000 | Tick the actor comes into the film: before it the actor is not drawn and check_film leaves it out. 0 for the start. |
| `leavesAt` | integer | -1 to 100000000 | Tick the actor has left the film (not drawn from it on), after appearsAt; -1 for never. |
| `showName` | boolean |  | Shows the name above the actor. |
| `pose` | one of `STANDING`, `CROUCHING`, `SWIMMING`, `FALL_FLYING`, `SLEEPING`, `SPIN_ATTACK`, `SITTING` |  | Pose: STANDING, CROUCHING, SWIMMING, FALL_FLYING, SLEEPING, SPIN_ATTACK, SITTING. |
| `groundSnap` | boolean |  | Keeps the feet on the ground between keyframes (not for flying mobs). |
| `faceMovement` | boolean |  | The body turns the way the actor walks while it moves (the keyframe yaw holds while it stands). On for new actors. |
| `talkMotion` | boolean |  | While an audio clip placed on the actor (anchor ENTITY, actor:<id>) plays, the head dips with the loudness of the voice and the hands make the 'talk' gesture under the actor's own poses. On by default; game sound clips do not count. |
| `mainHand` | string |  | Item in the mainHand slot, such as minecraft:diamond_sword; an empty string clears it. Object actors: the item or block they show. |
| `offHand` | string |  | Item in the offHand slot, such as minecraft:diamond_sword; an empty string clears it. |
| `head` | string |  | Item in the head slot, such as minecraft:diamond_sword; an empty string clears it. |
| `chest` | string |  | Item in the chest slot, such as minecraft:diamond_sword; an empty string clears it. |
| `legs` | string |  | Item in the legs slot, such as minecraft:diamond_sword; an empty string clears it. |
| `feet` | string |  | Item in the feet slot, such as minecraft:diamond_sword; an empty string clears it. |
| `skin` | string |  | Player actors: a PNG of the skins folder (list_files kind=skins), or an empty string for the skin of the account named by 'name'. |
| `slim` | boolean |  | Player actors wearing a skin file: slim (Alex) arms. |
| `hideSkinLayers` | boolean |  | Player actors: hides the outer layer of the skin (hat, jacket, sleeves, trousers). |
| `hiddenParts` | array of string | 0 to 6 items | Player actors: body parts hidden, among head, body, left_arm, right_arm, left_leg, right_leg; an empty list shows them all. |
| `hiddenArmor` | array of string | 0 to 4 items | Armor pieces not drawn, among head, chest, legs, feet; the equipment stays set. An empty list shows them all. |
| `model` | string |  | Model actors: a Blockbench file of the models folder (list_files kind=models). |
| `modelAnimation` | string |  | Model actors: animation played in a loop when no action plays another one; empty for none. |
| `modelScale` | number | 0.05 to 50 | Model actors: scale of the model. |
| `scale` | number | 0.05 to 10 | Render scale around the feet, 0.05 to 10 (1 leaves the actor as it is). |
| `spin` | number | -3600 to 3600 | Object actors: degrees a second it turns end over end (a thrown object), 0 for none. |
| `tick` | integer | 0 to 100000000 | add: tick of the first keyframe (the play head when left out). Skin, visibility and equipment changes: their tick. |
| `effect` | one of `NONE`, `SCALE`, `SINK`, `SPIN`, `POOF` |  | add_visibility_key: NONE, SCALE, SINK, SPIN, POOF (NONE when left out). SCALE pops with an overshoot, SINK rises from or sinks into the ground, SPIN turns while it grows or shrinks, POOF switches at once with a burst of smoke. |
| `duration` | integer | 1 to 200 | add_visibility_key: ticks the effect lasts. |
| `slot` | one of `mainHand`, `offHand`, `head`, `chest`, `legs`, `feet` |  | Equipment changes: the slot. |
| `item` | string |  | add_equipment_change: item id such as minecraft:iron_sword, or an empty string to empty the slot. |
| `sound` | boolean |  | add_equipment_change: plays the item's equip sound when the play head passes the change. |
| `x` | number | -30000000 to 30000000 | add: X of the feet. |
| `y` | number | -30000000 to 30000000 | add: Y of the feet; left out with x and z, the actor stands on the ground there. |
| `z` | number | -30000000 to 30000000 | add: Z of the feet. |
| `yaw` | number | -3600 to 3600 | add: the way the actor faces, in degrees (0 south); toward the camera when left out. |

### `edit_actor_keyframe` (Edit an actor keyframe)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a keyframe of an actor: where its feet are and the way it faces at a tick; the actor walks between keyframes. A new keyframe at a tick replaces the one there. Without a position, the actor stands under the camera, as the editor's keyframe button does.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove` | required | add, update or remove. |
| `actor` | string | required | Id or exact name of the actor. |
| `tick` | integer | 0 to 100000000 | Tick of the keyframe; add: the play head when left out. |
| `newTick` | integer | 0 to 100000000 | update: moves the keyframe to this tick. |
| `x` | number | -30000000 to 30000000 | X of the feet. |
| `y` | number | -30000000 to 30000000 | Y of the feet; left out with x and z, on the ground there. |
| `z` | number | -30000000 to 30000000 | Z of the feet. |
| `yaw` | number | -3600 to 3600 | The way the actor faces, in degrees (0 south, 90 west). |
| `pitch` | number | -90 to 90 | Head pitch in degrees, positive looks down. |
| `snap` | one of `on`, `off`, `actor` |  | Ground snapping from this keyframe to the next: on, off, or actor (follow the actor's groundSnap, the default). While snapping, a height more than 1 block over the ground or 0.5 under its surface is kept, unless both keyframes of the stretch stand on the ground. |

### `edit_actor_action` (Edit an actor action)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a timed action of an actor: one shot animations (SWING_MAIN, HURT, JUMP...) and states held for 'duration' ticks or until the next IDLE (WALK, SIT, SLEEP, WAVE, LOOK_AT, WALK_TO, FOLLOW, EMOTE, DANCE...). An action is found by its tick and type. Parameters: LOOK_AT camera, an actor, speaker (whoever has spoken last, see talkMotion) or 'x y z', then '|head' to turn the head smoothly within the neck's limits or '|body' to let the body follow past 45 degrees; WANDER a radius; WALK_TO and RUN_TO 'x y z' (or 'target'); FOLLOW 'recorder|2.5'; ANIMATION a model animation, '|once' to play it once; ENTITY_EVENT an event byte; EMOTE an Emotecraft emote; DANCE 'style|bpm|origin tick'; CUSTOM_EMOTE 'file:animation'.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove` | required | add, update or remove. |
| `actor` | string | required | Id or exact name of the actor. |
| `tick` | integer | 0 to 100000000 | Tick of the action; add: the play head when left out. |
| `type` | one of `IDLE`, `WALK`, `RUN`, `SWING_MAIN`, `SWING_OFF`, `ATTACK`, `HURT`, `JUMP`, `DEATH`, `CROUCH`, `SIT`, `SLEEP`, `SWIM`, `ELYTRA`, `SPIN_ATTACK`, `USE_ITEM`, `BLOCK`, `BOW`, `EAT`, `AGGRESSIVE`, `WAVE`, `POINT`, `CHEER`, `HANDS_UP`, `LOOK_AT`, `LOOK_AROUND`, `WANDER`, `WALK_TO`, `RUN_TO`, `FOLLOW`, `FLY`, `ANIMATION`, `ENTITY_EVENT`, `EMOTE`, `DANCE`, `CUSTOM_EMOTE` |  | Type of the action: IDLE, WALK, RUN, SWING_MAIN, SWING_OFF, ATTACK, HURT, JUMP, DEATH, CROUCH, SIT, SLEEP, SWIM, ELYTRA, SPIN_ATTACK, USE_ITEM, BLOCK, BOW, EAT, AGGRESSIVE, WAVE, POINT, CHEER, HANDS_UP, LOOK_AT, LOOK_AROUND, WANDER, WALK_TO, RUN_TO, FOLLOW, FLY, ANIMATION, ENTITY_EVENT, EMOTE, DANCE, CUSTOM_EMOTE. |
| `newTick` | integer | 0 to 100000000 | update: moves the action to this tick. |
| `duration` | integer | 0 to 72000 | Ticks the state lasts; 0 holds it until the next IDLE action (or the natural length of a one shot). |
| `param` | string |  | Parameter of the action (see the description); its default when left out on add. |
| `target` | array of number | 3 to 3 items | WALK_TO and RUN_TO: the destination [x, y, z] (sets param). |
| `clipFrom` | integer | 0 to 100000000 | EMOTE, CUSTOM_EMOTE: first emote tick played. |
| `clipTo` | integer | -1 to 100000000 | EMOTE, CUSTOM_EMOTE: last emote tick played, -1 for the end. |
| `blend` | integer | 0 to 40 | CUSTOM_EMOTE: ticks it crossfades in from the pose or emote before it (4 by default; the last emote also fades out over its own blend). |

### `walk_actor` (Walk an actor from A to B)

*changes things (refused when `readOnly` is on)*

Makes an actor walk from where it stands at 'tick' to 'to', going around the blocks of the replay world (a way over the ground: one block up, three down, no squeezing through corners, at most 96 blocks; it climbs full blocks, slabs and stairs and goes around furniture, fences, walls, posts and other partial blocks), then turn to 'facing'. Writes one WALK_TO (or RUN_TO) action 'x y z|path|facing' ('x y z|path|over|facing' without avoidFurniture); without 'duration' it walks at walking speed (running speed with run), with one the gait follows the speed. The legs follow the distance really walked, so the feet do not slide. Refused, with the reason, when there is no way: no ground at either end, closed in, or too far.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `actor` | string | required | Id or exact name of the actor. |
| `to` | array of number | required, 3 to 3 items | The destination [x, y, z]. |
| `tick` | integer | 0 to 100000000 | Tick the walk starts; the play head when left out. |
| `run` | boolean | default `false` | Runs instead of walking. |
| `facing` | number | -360 to 360 | Yaw the actor turns to once there, degrees (0 faces south, 90 west). |
| `duration` | integer | 0 to 72000 | Ticks the walk takes; 0 uses the walking or running speed. |
| `avoidFurniture` | boolean | default `true` | Never steps on furniture, even one block high with a flat top (tables, beds); false lets the way climb onto those. |

### `seat_actor` (Seat an actor)

*changes things (refused when `readOnly` is on)*

Sits an actor on what is under its hips: the top of the collision shape of the block there (a slab, stairs, a full block, a chair of any shape), or of the block 0.15 behind the hips, so a seat on the edge of a block leaves the legs over the edge. The height comes from the pose: with a SIT action the keyframe is the seat, with a sitting pose (pose track, library pose) the feet go under the seat by the pose's own lift and ground snapping stops there; an actor that neither sits nor has a sitting pose gets a SIT action. Writes one keyframe at 'tick'.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `actor` | string | required | Id or exact name of the actor. |
| `tick` | integer | 0 to 100000000 | Tick of the keyframe; the play head when left out. |
| `x` | number | -30000000 to 30000000 | X of the hips; where the actor is at 'tick' when left out. |
| `z` | number | -30000000 to 30000000 | Z of the hips; where the actor is at 'tick' when left out. |
| `y` | number | -30000000 to 30000000 | Height the seat is searched under (3 blocks down); half a block above the hips when left out. |
| `yaw` | number | -3600 to 3600 | The way the actor faces, in degrees (0 south, 90 west); its own when left out. |

### `give_action_to_group` (Give an action to a group of actors)

*changes things (refused when `readOnly` is on)*

Copies an action of one actor (found by its tick and type, as edit_actor_action does) to a group of actors, each starting 0 to 'spread' ticks later so a crowd does not move as one. 'variation' makes each emote up to that many percent faster or slower, or each other action with a duration that much longer or shorter. The offsets come from 'seed' and each actor's id: the same call always writes the same actions. A copy replaces the same gesture given before (same type and parameter, up to 200 ticks after it).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `actor` | string | required | Id or exact name of the actor holding the action. |
| `tick` | integer | required, 0 to 100000000 | Tick of the action. |
| `type` | one of `IDLE`, `WALK`, `RUN`, `SWING_MAIN`, `SWING_OFF`, `ATTACK`, `HURT`, `JUMP`, `DEATH`, `CROUCH`, `SIT`, `SLEEP`, `SWIM`, `ELYTRA`, `SPIN_ATTACK`, `USE_ITEM`, `BLOCK`, `BOW`, `EAT`, `AGGRESSIVE`, `WAVE`, `POINT`, `CHEER`, `HANDS_UP`, `LOOK_AT`, `LOOK_AROUND`, `WANDER`, `WALK_TO`, `RUN_TO`, `FOLLOW`, `FLY`, `ANIMATION`, `ENTITY_EVENT`, `EMOTE`, `DANCE`, `CUSTOM_EMOTE` |  | Type of the action, when several share the tick. |
| `to` | array of string | required, 0 to 64 items | The group: actor ids or names, and collection:<id> for every actor of a scene tree collection and its sub collections. |
| `spread` | integer | 0 to 200, default `10` | Largest start offset in ticks. |
| `variation` | integer | 0 to 50, default `0` | Largest speed or length change in percent. |
| `seed` | integer | 0 to 2147483647, default `1` | Seed of the offsets; another seed gives another crowd. |

### `edit_entity` (Edit a recorded entity)

*changes things (refused when `readOnly` is on)*

Changes how a recorded entity shows in the replay and the videos, as the Entities tab does: hidden (from hideFrom to hideTo), its sounds scaled or muted, scaled, glowing, a recorded player's skin layers, body parts, armor and skin changes; set_offset moves it by an offset from a tick. reset drops every change of the entity. hide_type and show_type hide every entity of a type (entity=... is then left out). Actors are edited with edit_actor.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `update`, `reset`, `set_offset`, `remove_offset`, `add_skin_change`, `remove_skin_change`, `hide_type`, `show_type` | required | update, reset, set_offset, remove_offset, add_skin_change, remove_skin_change, hide_type or show_type. |
| `entity` | string |  | The entity: an id from list_entities, a UUID (any tick: the edit holds for the whole replay) or the name of a player of the tab list (list_players). |
| `type` | string |  | hide_type, show_type: an entity type id such as minecraft:bat. |
| `hidden` | boolean |  | Hides the entity from hideFrom to hideTo. |
| `hideFrom` | integer | 0 to 100000000 | First tick it is hidden. |
| `hideTo` | integer | -1 to 100000000 | Last tick it is hidden, -1 for the end of the replay. |
| `hideEffect` | one of `NONE`, `SCALE`, `SINK`, `SPIN`, `POOF` |  | How it leaves at hideFrom and comes back after hideTo: NONE, SCALE, SINK, SPIN, POOF (NONE switches at once). |
| `hideEffectTicks` | integer | 1 to 200 | Ticks the hide effect lasts. |
| `soundGain` | number | 0 to 4 | Volume of its sounds, 0 to 4 (1 leaves them as they are). |
| `muted` | boolean |  | Silences its sounds. |
| `scale` | number | 0.05 to 10 | Render scale around the feet, 0.05 to 10. |
| `glow` | boolean |  | Outlined through walls in its team colour. |
| `hideSkinLayers` | boolean |  | Recorded players: hides the outer layer of the skin. |
| `hiddenParts` | array of string | 0 to 6 items | Recorded players: body parts hidden, among head, body, left_arm, right_arm, left_leg, right_leg; an empty list shows them all. |
| `hiddenArmor` | array of string | 0 to 4 items | Armor pieces not drawn, among head, chest, legs, feet; an empty list shows them all. |
| `tick` | integer | 0 to 100000000 | set_offset, remove_offset, skin changes: tick (the play head when left out). |
| `x` | number | -64 to 64 | set_offset: X offset in blocks. |
| `y` | number | -64 to 64 | set_offset: Y offset in blocks. |
| `z` | number | -64 to 64 | set_offset: Z offset in blocks. |
| `yaw` | number | -180 to 180 | set_offset: turn in degrees. |
| `skin` | string |  | add_skin_change: a PNG of the skins folder, or an empty string for the recorded skin. |
| `slim` | boolean |  | add_skin_change: slim (Alex) arms. |

### `list_emotes` (Emotes for actors)

*reads only*

The emotes a humanoid actor can play with a CUSTOM_EMOTE action (param 'id' or 'id|speed'): the ones built into the mod (ids justreplay:...) and the Blockbench and Emotecraft files of the justreplay/emotes folder, with their length in ticks and whether they loop or hold their last frame; files that cannot be read are listed with why.

No arguments.

## Audio, effects, overlays and world settings

### `edit_audio_track` (Edit an audio track)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes an audio track of the edit (music and sound design mixed over the game sounds). Removing a track removes its clips; the audio files stay.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove` | required | add, update or remove. |
| `track` | string |  | update, remove: id or exact name of the track. |
| `name` | string |  | Name of the track. |
| `volume` | number | 0 to 4 | Volume of the track, 0 to 4 (1 leaves the clips as they are). |
| `mute` | boolean |  | Silences the track. |
| `solo` | boolean |  | Plays only the solo tracks. |
| `crossfade` | boolean |  | Overlapping clips crossfade instead of adding up. |
| `voice` | boolean |  | Holds voices: the music goes down under it when duckMusic is on. |

### `edit_audio_clip` (Edit an audio clip)

*changes things (refused when `readOnly` is on)*

Adds, changes, moves to another track or removes a clip of an audio file (list_files kind=audio) on a track. A clip starts at a timeline tick ('start', the play head for a new one) and plays its file from 'in' to 'out' (source ticks, the whole file by default), at a volume with fades, a speed and an optional loop. A new clip goes on 'track', else the first track (made when there is none). A clip is heard the same everywhere (anchor GLOBAL), or from a point (POSITION) or an entity it follows (ENTITY): louder near the camera, silent past 'range', panned to the side of the picture it is on, in the preview and the videos. The file is decoded first, which takes a moment for a long one.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `move`, `remove` | required | add, update, move or remove. |
| `clip` | string |  | update, move, remove: id of the clip. |
| `track` | string |  | add: the track it goes on. move: the track it moves to. Id or exact name. |
| `file` | string |  | add: a file of the audio folder (list_files kind=audio), or a Minecraft sound effect 'sound:<sound event id>' such as sound:minecraft:entity.creeper.primed (speed = pitch). |
| `anchor` | one of `GLOBAL`, `POSITION`, `ENTITY` |  | Where it is heard from: GLOBAL (everywhere the same, the default), POSITION ('position') or ENTITY ('entity'). |
| `position` | array of number | 3 to 3 items | POSITION: the point [x, y, z] it is heard from. |
| `entity` | string |  | ENTITY: the entity it follows (list_entities gives the ids), actor:<id>, or recorder. A recorded entity must be in the replay at the clip's start. |
| `range` | number | 1 to 512 | POSITION, ENTITY: distance in blocks at which it fades to silence, 1 to 512 (16 by default). |
| `spatial` | number | 0 to 1 | POSITION, ENTITY: share placed against the camera, 0 (heard as a global clip) to 1 (the default). |
| `start` | integer | 0 to 100000000 | Timeline tick where the clip starts (the play head for a new clip). |
| `in` | number | 0 to 100000000 | First source tick played (trim). |
| `out` | number | 0 to 100000000 | Source tick where it stops, or wraps when looping (the end of the file for a new clip). |
| `volume` | number | 0 to 4 | Volume, 0 to 4. |
| `fadeIn` | integer | 0 to 100000000 | Fade in, in ticks from the start of the clip. |
| `fadeOut` | integer | 0 to 100000000 | Fade out, in ticks before the end of the clip. |
| `fadeCurve` | one of `LINEAR`, `EQUAL_POWER`, `EXPONENTIAL` |  | Shape of both fades: LINEAR, EQUAL_POWER or EXPONENTIAL. |
| `loop` | boolean |  | Repeats the trimmed part for 'length' ticks. |
| `length` | integer | 1 to 100000000 | Looping clips: length on the timeline, in ticks. |
| `offset` | number | 0 to 100000000 | Looping clips: source position at the start of the clip, in ticks after 'in'. |
| `speed` | number | 0.5 to 2 | Playback rate, 0.5 to 2; the pitch follows. |

### `set_audio_mix` (Set the sound mix)

*changes things (refused when `readOnly` is on)*

Sets the mix of the recorded sounds under the audio tracks: their volume, the volume of each kind of game sound (footsteps, players, blocks, hostile, neutral, ambient, weather, records), muting them, the recorded voice chat, ducking (game sounds and voices lowered while a clip plays), the music lowered under the voices (voice chat and voice tracks) and the loudness target of the exported sound.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `gameVolume` | number | 0 to 1 | Volume of the recorded game sounds, 0 to 1. |
| `soundGains` | object |  | Volume of kinds of game sounds, 0 to 4, such as {"footsteps": 0.5}; null for the default of a kind. |
| `muteGame` | boolean |  | Silences the recorded game sounds (the voices keep their own switch). |
| `voices` | boolean |  | Plays the recorded voice chat and puts it in the videos. |
| `ducking` | boolean |  | Lowers the game sounds and voices while an audio clip plays. |
| `duckAmount` | number | 0 to 1 | How much ducking lowers them, 0 to 1. |
| `duckMusic` | boolean |  | Lowers the tracks not marked as voice while the voice chat or a voice track is heard. |
| `duckMusicAmount` | number | 0 to 1 | How much the music goes down under the voices, 0 to 1. |
| `loudnessTarget` | boolean |  | Brings the exported sound to the loudness target (applied at export only); switched on without loudness, the target is -14 LUFS. |
| `loudness` | number | -30 to -9 | Loudness target of the exported sound in LUFS, -30 to -9; switches the target on. |

### `edit_effect` (Edit an effect)

*changes things (refused when `readOnly` is on)*

Adds, changes, moves in the stack or removes a video effect, or sets and removes keyframes of its parameters. Effects apply in the order of the stack, to every camera or only while one camera is live. 'values' sets fixed values; an animated parameter follows its keyframes (set_key). FADE (to black), FLASH (white) and POWER_CUT (black, blinking) are added keyed at 'tick': a flash of half a second, a one second fade that stays black, a two second power cut. Types and parameters: EXPOSURE [exposure -3..3, brightness -0.5..0.5]; CONTRAST [contrast 0..2]; SATURATION [saturation 0..2]; TEMPERATURE [temperature -1..1, tint -1..1]; HUE [hue -180..180]; VIGNETTE [amount 0..1, softness 0.05..1]; GRAIN [amount 0..1, size 1..4]; BLACK_WHITE [amount 0..1]; SEPIA [amount 0..1]; LUT [amount 0..1]; SHARPEN [amount 0..2]; BLUR [radius 0..24]; CHROMATIC [amount 0..12]; DEPTH_OF_FIELD [focus 0.5..256, range 0..64, blur 0..24]; LETTERBOX [ratio (0..3: 2.39:1, 1.85:1, 2:1, 4:3), amount 0..1]; FADE [amount 0..1]; FLASH [amount 0..1]; POWER_CUT [amount 0..1, speed 0.5..20].

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `move`, `remove`, `set_key`, `remove_key` | required | add, update, move, remove, set_key or remove_key. |
| `effect` | string |  | Id of the effect (all actions but add). |
| `type` | one of `EXPOSURE`, `CONTRAST`, `SATURATION`, `TEMPERATURE`, `HUE`, `VIGNETTE`, `GRAIN`, `BLACK_WHITE`, `SEPIA`, `LUT`, `SHARPEN`, `BLUR`, `CHROMATIC`, `DEPTH_OF_FIELD`, `LETTERBOX`, `FADE`, `FLASH`, `POWER_CUT` |  | add: the type of effect. |
| `camera` | string |  | Id or exact name of the camera it is bound to, or an empty string for every camera. |
| `enabled` | boolean |  | Switches the effect on or off. |
| `values` | object |  | Fixed values of parameters, such as {"amount": 0.4}. |
| `file` | string |  | LUT effects: a file of the luts folder (list_files kind=luts). |
| `index` | integer | 0 to 1000 | add, move: position in the stack, 0 first (the end when left out). |
| `param` | string |  | set_key, remove_key: the parameter. |
| `tick` | integer | 0 to 100000000 | set_key, remove_key: tick of the keyframe; add: where a screen fade starts (the play head when left out). |
| `value` | number | -1000000 to 1000000 | set_key: value of the parameter at the tick. |
| `ease` | boolean |  | set_key: smooths the change that starts at this keyframe. |

### `set_effects` (Set the effect chain and fades)

*changes things (refused when `readOnly` is on)*

Switches the whole effect chain on or off (filters, transitions and fades) and sets the fades from and to black (or white) at the start and end of an exported video.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `effectsEnabled` | boolean |  | Renders the effects, transitions and fades. |
| `fadeIn` | integer | 0 to 1200 | Fade in at the start of the export, in ticks. |
| `fadeOut` | integer | 0 to 1200 | Fade out at the end of the export, in ticks. |
| `fadeWhite` | boolean |  | The fades go through white instead of black. |

### `edit_overlay` (Edit an overlay)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a text or picture overlay placed in the world (at a position, on a block face, or following an entity), shown from 'start' to 'end', or sets and removes keyframes of its animated parameters (offset_x, offset_y, offset_z, scale, yaw, pitch, roll, opacity). A new overlay shows for 5 seconds from the play head, without fades unless fadeIn or fadeOut is given, 3 blocks in front of the view when no position is given. anchor=SCREEN makes a title drawn flat on the frame (screenX, screenY, pivot, screenSize, font, letterSpacing, lineSpacing, glow, inAnim, outAnim...), never shaking with the camera; its offsets move it in frame heights.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove`, `set_key`, `remove_key` | required | add, update, remove, set_key or remove_key. |
| `overlay` | string |  | Id or exact name of the overlay (all actions but add). |
| `type` | one of `TEXT`, `IMAGE` |  | add: TEXT (default) or IMAGE. |
| `name` | string |  | Name shown in the Overlays tab. |
| `visible` | boolean |  | Shows the overlay. |
| `anchor` | one of `POSITION`, `BLOCK`, `ENTITY`, `SCREEN` |  | POSITION (x, y, z), BLOCK (a face of 'block') or ENTITY (follows 'entity'). |
| `face` | one of `DOWN`, `UP`, `NORTH`, `SOUTH`, `WEST`, `EAST` |  | BLOCK: the face of the block it lies on. |
| `facing` | one of `BILLBOARD`, `FIXED`, `FLAT` |  | BILLBOARD turns to the camera, FIXED keeps its yaw and pitch, FLAT lies on the block face (BLOCK only). |
| `throughWalls` | boolean |  | Drawn through walls. |
| `start` | integer | 0 to 100000000 | First tick shown. |
| `end` | integer | 1 to 100000000 | Tick it disappears. |
| `fadeIn` | integer | 0 to 1200 | Fade in, in ticks. |
| `fadeOut` | integer | 0 to 1200 | Fade out, in ticks. |
| `text` | string |  | TEXT: the text, \n for a new line; formatting codes with the section sign are kept. |
| `fontSize` | number | 0.01 to 16 | TEXT: size of a line in blocks. |
| `color` | string |  | TEXT: colour of the text, #RRGGBB. |
| `align` | one of `LEFT`, `CENTER`, `RIGHT` |  | TEXT: LEFT, CENTER or RIGHT. |
| `shadow` | boolean |  | TEXT: drop shadow. |
| `outline` | boolean |  | TEXT: outline. |
| `outlineColor` | string |  | TEXT: colour of the outline, #RRGGBB. |
| `plate` | boolean |  | TEXT: a plate behind the text. |
| `plateColor` | string |  | TEXT: colour of the plate, #RRGGBB. |
| `plateOpacity` | number | 0 to 1 | TEXT: opacity of the plate, 0 to 1. |
| `padding` | number | 0 to 32 | TEXT: room around the text on the plate. |
| `image` | string |  | IMAGE: a file of the images folder (list_files kind=images). |
| `width` | number | 0.05 to 256 | IMAGE: width in blocks. |
| `height` | number | 0.05 to 256 | IMAGE: height in blocks (with keepAspect=false). |
| `keepAspect` | boolean |  | IMAGE: keeps the picture's shape. |
| `tint` | string |  | IMAGE: colour multiplied with the picture, #RRGGBB. |
| `screenX` | number | -1 to 2 | SCREEN: place across the frame, 0 left to 1 right. |
| `screenY` | number | -1 to 2 | SCREEN: place down the frame, 0 top to 1 bottom. |
| `pivot` | one of `TOP_LEFT`, `TOP`, `TOP_RIGHT`, `LEFT`, `CENTER`, `RIGHT`, `BOTTOM_LEFT`, `BOTTOM`, `BOTTOM_RIGHT` |  | SCREEN: point of the title placed at screenX, screenY. |
| `screenSize` | number | 0.005 to 2 | SCREEN: height of a line of text (or of the picture) in frame heights, so 720p and 4K look alike (0.08 = 8%). |
| `font` | string |  | SCREEN TEXT: font id: minecraft:default, minecraft:uniform, minecraft:alt, minecraft:illageralt or a resource pack font (namespace:path). |
| `letterSpacing` | number | -4 to 32 | SCREEN TEXT: extra room between letters, in text pixels (a line is 9). |
| `lineSpacing` | number | -4 to 32 | SCREEN TEXT: extra room between lines, in text pixels. |
| `glow` | boolean |  | SCREEN: a soft glow around the letters or the picture. |
| `glowColor` | string |  | SCREEN: colour of the glow, #RRGGBB. |
| `glowRadius` | number | 0.5 to 16 | SCREEN: reach of the glow, in text pixels. |
| `glowStrength` | number | 0 to 1 | SCREEN: strength of the glow, 0 to 1. |
| `inAnim` | one of `NONE`, `FADE`, `SLIDE_LEFT`, `SLIDE_RIGHT`, `SLIDE_UP`, `SLIDE_DOWN`, `ZOOM`, `POP`, `TYPEWRITER`, `TRACKING`, `CASCADE` |  | SCREEN: entrance over fadeIn ticks. |
| `outAnim` | one of `NONE`, `FADE`, `SLIDE_LEFT`, `SLIDE_RIGHT`, `SLIDE_UP`, `SLIDE_DOWN`, `ZOOM`, `POP`, `TYPEWRITER`, `TRACKING`, `CASCADE` |  | SCREEN: exit over fadeOut ticks. |
| `inEase` | one of `LINEAR`, `EASE_IN`, `EASE_OUT`, `EASE_IN_OUT`, `BACK` |  | SCREEN: easing of the entrance. |
| `outEase` | one of `LINEAR`, `EASE_IN`, `EASE_OUT`, `EASE_IN_OUT`, `BACK` |  | SCREEN: easing of the exit. |
| `x` | number | -30000000 to 30000000 | POSITION: X in the world. |
| `y` | number | -30000000 to 30000000 | POSITION: Y in the world. |
| `z` | number | -30000000 to 30000000 | POSITION: Z in the world. |
| `block` | array of number | 3 to 3 items | BLOCK: the block [x, y, z] whose face holds it. |
| `entity` | string |  | ENTITY: the entity it follows (list_entities gives the ids), actor:<id>, or recorder. |
| `values` | object |  | Fixed values of the animated parameters, such as {"scale": 2}. |
| `param` | string |  | set_key, remove_key: offset_x, offset_y, offset_z, scale, yaw, pitch, roll or opacity. |
| `tick` | integer | 0 to 100000000 | set_key, remove_key: tick of the keyframe (the play head when left out). |
| `value` | number | -1000000 to 1000000 | set_key: value of the parameter at the tick. |
| `ease` | boolean |  | set_key: smooths the change that starts at this keyframe. |

### `set_world` (Set the world)

*changes things (refused when `readOnly` is on)*

Sets the time of day, moon, weather, fog, night vision and particles shown over the recording (RECORDED keeps what was recorded), or keyframes the time, rain or thunder (set_key, remove_key, clear_keys). A time keyframe fixes the time, as the World tab does.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `set`, `set_key`, `remove_key`, `clear_keys` | default `"set"` | set (default), set_key, remove_key or clear_keys. |
| `timeMode` | one of `RECORDED`, `FIXED` |  | RECORDED keeps the recorded time, FIXED shows 'time' (or its keyframes). |
| `time` | number | 0 to 24000 | FIXED: time of day, 0 to 24000 (0 is sunrise, 6000 noon, 18000 midnight). |
| `moonPhase` | integer | -1 to 7 | Moon phase 0 to 7, -1 for the recorded one. |
| `weather` | one of `RECORDED`, `CLEAR`, `RAIN`, `THUNDER` |  | RECORDED, CLEAR, RAIN or THUNDER. |
| `rain` | number | 0 to 1 | Strength of the rain, 0 to 1. |
| `thunder` | number | 0 to 1 | Strength of the thunder, 0 to 1. |
| `nightVision` | boolean |  | Lights the world as night vision does. |
| `fog` | one of `NORMAL`, `REDUCED`, `OFF` |  | NORMAL, REDUCED or OFF. |
| `particles` | one of `ALL`, `NONE`, `CHOSEN` |  | ALL, NONE, or CHOSEN (all but hiddenParticles). |
| `hiddenParticles` | array of string | 0 to 256 items | CHOSEN: particle type ids not drawn, such as minecraft:smoke. |
| `key` | one of `time`, `rain`, `thunder` |  | set_key, remove_key, clear_keys: time, rain or thunder. |
| `tick` | integer | 0 to 100000000 | set_key, remove_key: tick of the keyframe (the play head when left out). |
| `value` | number | 0 to 24000 | set_key: time of day (0 to 24000) or strength (0 to 1). |
| `hold` | boolean |  | set_key: holds the value until the next keyframe (no blend); left out, the key keeps its setting. |

## Generate

### `list_media_services` (List media services)

*reads only*

The media services the player set up in the settings (Media services...): name, what each can make (VOICE, EFFECT, MUSIC, VOICE_CHANGE, IMAGE), its template (ELEVENLABS or HTTP), the host it is sent to, whether a key is saved and the default voice. Keys are never shown. Empty when none is set up: only the player can add one.

No arguments.

### `generate_media` (Generate a medium)

*changes things (refused when `readOnly` is on)*

Asks a media service of list_media_services for a voice (text to speech), a sound effect, music, a voice change of an audio clip or a picture, saves the file in the audio or images folder and puts it in the project as one undo step. Audio goes on 'track' (else the first, made when there is none) at 'start' (the play head by default); with 'actor' it is heard from that actor (3D sound). A picture goes into the IMAGE overlay 'overlay'. The clip or overlay keeps the prompt and service, so the player can regenerate it. Paid services use the player's credits: generate what the scene needs, once. Takes up to 180 s. Several lines: one batch of generate_media calls.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `service` | string | required | Name of the service, as list_media_services gives it. |
| `kind` | one of `VOICE`, `EFFECT`, `MUSIC`, `VOICE_CHANGE`, `IMAGE` |  | What to make; the service's only kind by default. |
| `prompt` | string |  | VOICE: the text spoken. EFFECT, MUSIC, IMAGE: what it should sound or look like. |
| `seconds` | number | 0 to 600 | EFFECT, MUSIC: wanted length, 0 lets the service choose (EFFECT 0.5 to 30.0, MUSIC 3.0 to 600.0). |
| `voice` | string |  | VOICE, VOICE_CHANGE: voice id of the service; the service's default voice when absent. |
| `source` | string |  | VOICE_CHANGE: the file of the audio folder spoken again (list_files kind=audio). |
| `track` | string |  | Audio: the track it goes on, id or exact name. |
| `start` | integer | 0 to 100000000 | Audio: timeline tick of the clip (the play head by default). |
| `actor` | string |  | Audio: actor id or name the clip is heard from. |
| `overlay` | string |  | IMAGE: id or name of the IMAGE overlay that shows the picture. |

## Sky and fog, block changes, volume keys, subtitles

### `set_world_mood` (Set the sky, fog and lightning)

*changes things (refused when `readOnly` is on)*

Sets the colour laid over the sky and over the fog, the fog density, or keyframes them (set_key, remove_key, clear_keys with key sky, fog_color or fog_density); strikes lightning at a tick (strike: at x y z, or in front of the camera without them), remove_strike, clear_strikes. Shown in playback, frames and exports.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `set`, `set_key`, `remove_key`, `clear_keys`, `strike`, `remove_strike`, `clear_strikes` | default `"set"` | set (default), set_key, remove_key, clear_keys, strike, remove_strike or clear_strikes. |
| `key` | one of `sky`, `fog_color`, `fog_density` |  | set_key, remove_key, clear_keys: sky, fog_color or fog_density. |
| `tick` | integer | 0 to 1073741823 | set_key, remove_key, strike, remove_strike: the tick (the play head when left out). |
| `color` | string |  | set_key of sky or fog_color: the colour #RRGGBB. |
| `mix` | number | 0 to 1 | set_key of sky or fog_color: 0 to 1 (1 by default). |
| `value` | number | 0.05000000074505806 to 20 | set_key of fog_density: the density. |
| `hold` | boolean |  | set_key: holds the value until the next keyframe (no blend); left out, the key keeps its setting. |
| `x` | number | -30000000 to 30000000 | strike: x of the bolt. |
| `y` | number | -2048 to 2048 | strike: y of the bolt. |
| `z` | number | -30000000 to 30000000 | strike: z of the bolt. |
| `duration` | integer | 0 to 1200 | strike: ticks the bolt shows (0 or left out: the game's own bolt, a few ticks). |
| `skyColorOn` | boolean |  | Lays skyColor over the sky. |
| `skyColor` | string |  | Sky colour #RRGGBB (without keyframes). |
| `skyMix` | number | 0 to 1 | How much the sky colour covers the game's sky, 0 to 1. |
| `fogColorOn` | boolean |  | Lays fogColor over the fog and the horizon. |
| `fogColor` | string |  | Fog colour #RRGGBB (without keyframes). |
| `fogMix` | number | 0 to 1 | How much the fog colour covers the game's fog, 0 to 1. |
| `fogDensity` | number | 0.05000000074505806 to 20 | Fog density: 1 = the game's fog, 2 = twice as close, 0.5 = twice as far. |

### `edit_block_change` (Change blocks over time)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a block change of the replayed world: a box (corner 'corner1' to 'corner2', inclusive, at most 32768 blocks) hidden, placed, replaced or filled over a span of ticks. The recording is not changed: the recorded blocks come back when the span ends or the change is removed. clear removes them all.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove`, `clear` | required | add, update, remove or clear. |
| `id` | string |  | update, remove: id of the block change. |
| `corner1` | array of number | 3 to 3 items | add, update: first corner [x, y, z] (block coordinates). |
| `corner2` | array of number | 3 to 3 items | add, update: second corner [x, y, z]; the first corner alone gives one block. |
| `name` | string |  | Name shown in the list. |
| `blockAction` | one of `HIDE`, `PLACE`, `REPLACE`, `FILL` |  | HIDE (blocks become air), PLACE (fills the air), REPLACE (changes blocks that are there) or FILL (the whole box). |
| `block` | string |  | Block in command syntax, minecraft:oak_stairs[facing=east]. |
| `from` | integer | 0 to 1073741823 | First tick of the change; on add, the play head when left out. |
| `to` | integer | -1 to 1073741823 | Last tick of the change, -1 for the end of the replay. |
| `enabled` | boolean |  | Off keeps the change without showing it. |

### `set_volume_keys` (Animate the volume of an audio track)

*changes things (refused when `readOnly` is on)*

Volume automation of an audio track: set_key puts a gain (0 to 2, multiplied with the track volume) at a tick, remove_key and clear_keys remove them. Heard in the preview and in exports.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `track` | string | required | Id or exact name of the track. |
| `action` | one of `set_key`, `remove_key`, `clear_keys` | required | set_key, remove_key or clear_keys. |
| `tick` | integer | 0 to 1073741823 | set_key, remove_key: the tick (the play head when left out). |
| `value` | number | 0 to 2 | set_key: the gain, 0 to 2. |
| `ease` | boolean |  | set_key: smooths the change that starts at this key (true by default). |

### `edit_subtitle` (Edit the subtitles)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a subtitle (index from get_project, in start order), clear removes them all; 'burnIn' draws them on the frames, 'safeArea' wraps and keeps them inside the safe zones of each export format, 'srt' writes an .srt next to each exported video (a film gets one for the film).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove`, `clear`, `options` | required | add, update, remove, clear or options. |
| `index` | integer | 0 to 100000 | update, remove: index of the subtitle. |
| `burnIn` | boolean |  | options: draw the subtitles on the frames. |
| `safeArea` | boolean |  | options: keep the drawn subtitles inside the safe zones of the frame. |
| `srt` | boolean |  | options: write an .srt next to exported videos. |
| `text` | string |  | Text; \n starts a new line. |
| `start` | integer | 0 to 1073741823 | First tick shown. |
| `end` | integer | 1 to 1073741823 | Tick after the last one shown. |
| `color` | string |  | Text colour #RRGGBB. |
| `size` | number | 0.02 to 0.2 | Line height as a share of the frame height, 0.02 to 0.2. |
| `position` | one of `BOTTOM`, `TOP` |  | BOTTOM or TOP; drops a point given by x and y. |
| `x` | number | -0.5 to 1.5 | Centre of the text across the frame, 0 left to 1 right (placed by hand: position is then ignored). |
| `y` | number | -0.5 to 1.5 | Centre of the text down the frame, 0 top to 1 bottom. |
| `background` | boolean |  | A dark plate behind the text. |

### `import_script` (Import a script)

*changes things (refused when `readOnly` is on)*

Lays a film script on the timeline from 'start' (the cursor when left out): 'Name: line' becomes a subtitle and a clip on the Dialogue track placed on the actor of that name (silent, or 'Name: line {file}' with a file of the audio folder), '[shot name]' a marker, '(Name: action seconds)' an actor action (wave, point, sit...), any other '(...)' a marker note; '#' starts a comment. Lines follow each other, each lasting its reading time. Answers what was placed and the speakers no actor is named after.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `script` | string | required | The script, one entry a line. |
| `start` | integer | 0 to 1073741823 | First tick. |

## Scene effects and lights

### `edit_scene_fx` (Edit a scene effect)

*changes things (refused when `readOnly` is on)*

Lists, adds, changes or removes a scene effect, or sets and removes keyframes of its parameters. Kinds and their parameters (every kind also has offset_x, offset_y, offset_z): PARTICLES (rate, radius, height, velocity, spread, lifetime, size, max_screen); PARTICLE_TEXT (scale, yaw, reveal, dissolve, refresh, size, density, pitch, spin, wave, wave_length, wave_speed, scatter, spread); LIGHT (radius, level, falloff, flicker); SPOT_LIGHT (yaw, pitch, cone, softness, intensity, range, shadow, flicker, aim_x, aim_y, aim_z, beam); ORBIT (count, radius, height, speed, wobble, spin, scale, rise); SHOCKWAVE (radius, speed, height, width); COLLAPSE (radius, duration, lift, randomness, spin). An effect sits at a position (x, y, z) or follows an entity, from 'start' to 'end'; a new one lasts 5 seconds from the play head, 4 blocks in front of the view when no position is given. Everything is drawn on the client from the replay time and the seed: block copies float over the real blocks, the world never changes, particles spawn only while the replay plays or exports, except a sharp PARTICLE_TEXT (the default for new texts), placed on every frame, also paused.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `list`, `add`, `update`, `remove`, `set_key`, `remove_key` | required | list, add, update, remove, set_key or remove_key. |
| `fx` | string |  | Id or exact name of the effect (all actions but list and add). |
| `type` | one of `PARTICLES`, `PARTICLE_TEXT`, `LIGHT`, `SPOT_LIGHT`, `ORBIT`, `SHOCKWAVE`, `COLLAPSE` |  | add: the kind of effect. |
| `name` | string |  | Name shown in the Scene FX tab. |
| `enabled` | boolean |  | Turns the effect on. |
| `start` | integer | 0 to 100000000 | First tick of the effect. |
| `end` | integer | 1 to 100000000 | Last tick of the effect. |
| `seed` | integer | 0 to 2147483647 | Seed of its randomness: the same seed gives the same result. |
| `particle` | string |  | PARTICLES, PARTICLE_TEXT: particle id such as minecraft:end_rod; minecraft:dust takes 'color'. |
| `color` | string |  | Colour of dust particles, #RRGGBB. |
| `shape` | one of `POINT`, `SPHERE`, `RING`, `SPIRAL`, `CYLINDER`, `BEAM` |  | PARTICLES: POINT, SPHERE, RING, SPIRAL, CYLINDER or BEAM (to 'to'). |
| `text` | string |  | PARTICLE_TEXT: the text, \n for a new line. |
| `facing` | one of `CAMERA`, `FIXED` |  | PARTICLE_TEXT: CAMERA turns to the camera, FIXED keeps the 'yaw' parameter. |
| `order` | one of `LEFT_TO_RIGHT`, `RANDOM`, `CENTER_OUT` |  | PARTICLE_TEXT: order the points appear and fly off in. |
| `font` | string |  | PARTICLE_TEXT: game font id (minecraft:default, minecraft:alt, minecraft:illageralt, or one of a resource pack), or builtin for the built-in pixel font. A font without a bitmap draws with the built-in one. |
| `appear` | one of `REVEAL`, `SCATTER`, `DISSOLVE` |  | PARTICLE_TEXT: how it comes in over 'reveal' ticks: REVEAL in order, SCATTER flies together from 'scatter' blocks away, DISSOLVE in random order rising in. |
| `disappear` | one of `REVEAL`, `SCATTER`, `DISSOLVE` |  | PARTICLE_TEXT: how it goes out over the last 'dissolve' ticks: REVEAL erases in order, SCATTER flies apart, DISSOLVE drifts away. |
| `textRender` | one of `CLASSIC`, `SHARP` |  | PARTICLE_TEXT: SHARP places every point on every frame (full letters, also paused, after a seek and in exports; new texts), CLASSIC spawns particles on the ticks played (texts made before 1.4.0). |
| `textDensity` | one of `AUTO`, `LIGHT`, `NORMAL`, `DENSE`, `VERY_DENSE`, `ULTRA` |  | PARTICLE_TEXT, SHARP: particles per letter pixel side: LIGHT 1, NORMAL 2, DENSE 3, VERY_DENSE 4, ULTRA 6, AUTO from the text size and the camera distance (same in preview and export). |
| `textStyle` | one of `FILL`, `OUTLINE` |  | PARTICLE_TEXT, SHARP: FILL or OUTLINE (only the edge of the letters). |
| `color2` | string |  | PARTICLE_TEXT with minecraft:dust: #RRGGBB of the right edge (a gradient from 'color'), or none. |
| `blocks` | array of string | 0 to 16 items | ORBIT: block ids; empty takes the ground under the effect. |
| `origin` | one of `CENTER`, `EDGE` |  | COLLAPSE: the ground leaves from the CENTER or from the EDGE first. |
| `voidBehind` | boolean |  | COLLAPSE: a dark box hides the real block once its copy flew away. |
| `lightModel` | one of `OLD`, `NEW` |  | SPOT_LIGHT: colour model, NEW keeps the texture and its contrast (lights made now), OLD is the look of lights saved before 1.4.0. |
| `aim` | one of `FREE`, `POINT`, `TARGET` |  | SPOT_LIGHT: what it points at. FREE uses yaw and pitch; POINT always looks at aimPoint wherever the light is; TARGET follows aimTarget at aimPart. aim_x, aim_y, aim_z (keyable) move the aim point. |
| `aimPoint` | array of number | 3 to 3 items | SPOT_LIGHT aimed at a POINT: the point [x, y, z]. |
| `aimTarget` | string |  | SPOT_LIGHT aimed at a TARGET: recorder, actor:<id> or an entity UUID (list_entities). |
| `aimPart` | one of `HEAD`, `CHEST`, `CENTER`, `FEET` |  | SPOT_LIGHT aimed at a TARGET: the body part it looks at. |
| `x` | number | -30000000 to 30000000 | X of the effect in the world. |
| `y` | number | -30000000 to 30000000 | Y of the effect in the world. |
| `z` | number | -30000000 to 30000000 | Z of the effect in the world. |
| `to` | array of number | 3 to 3 items | PARTICLES with shape BEAM: the other end [x, y, z] in the world. Left out on add, the beam rises 4 blocks; moving the effect moves its end along. |
| `toOffset` | array of number | 3 to 3 items | PARTICLES with shape BEAM: the other end as [dx, dy, dz] from the effect, any direction (instead of 'to'). |
| `entity` | string |  | The entity it follows (list_entities gives the ids), actor:<id>, or recorder. |
| `values` | object |  | Fixed values of the parameters, such as {"rate": 20}. |
| `param` | string |  | set_key, remove_key: a parameter of the effect's kind. |
| `tick` | integer | 0 to 100000000 | set_key, remove_key: tick of the keyframe (the play head when left out). |
| `value` | number | -1000000 to 1000000 | set_key: value of the parameter at the tick. |
| `ease` | boolean |  | set_key: smooths the change that starts at this keyframe. |

### `edit_light` (Edit a projected light)

*changes things (refused when `readOnly` is on)*

Lists, adds, changes or removes a projected light (a SPOT_LIGHT scene effect): a spotlight with a cone, or a point light with point=true. It lights blocks and entities through a post pass over the frame (at most 16 lights drawn, the brightest near the camera and in view); with a shader pack it lights entities only. A new light sits at the camera and shines where the view looks unless x, y, z or aimAt say otherwise. Every value can be animated with set_key and param (yaw, pitch, cone, softness, intensity, range, shadow, flicker, beam, offset_x, offset_y, offset_z). flicker (blinks a second, 0 = steady) makes the light blink the same way on every play and export; beam (0 to 1, 0 = none) fills the cone with haze so the light shows in the air.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `list`, `add`, `update`, `remove`, `set_key`, `remove_key` | required | list, add, update, remove, set_key or remove_key. |
| `fx` | string |  | Id or exact name of the light (all actions but list and add). |
| `name` | string |  | Name shown in the Scene FX tab. |
| `enabled` | boolean |  | Turns the effect on. |
| `start` | integer | 0 to 100000000 | First tick of the effect. |
| `end` | integer | 1 to 100000000 | Last tick of the effect. |
| `seed` | integer | 0 to 2147483647 | Seed of its randomness: the same seed gives the same result. |
| `particle` | string |  | PARTICLES, PARTICLE_TEXT: particle id such as minecraft:end_rod; minecraft:dust takes 'color'. |
| `color` | string |  | Colour of dust particles, #RRGGBB. |
| `shape` | one of `POINT`, `SPHERE`, `RING`, `SPIRAL`, `CYLINDER`, `BEAM` |  | PARTICLES: POINT, SPHERE, RING, SPIRAL, CYLINDER or BEAM (to 'to'). |
| `text` | string |  | PARTICLE_TEXT: the text, \n for a new line. |
| `facing` | one of `CAMERA`, `FIXED` |  | PARTICLE_TEXT: CAMERA turns to the camera, FIXED keeps the 'yaw' parameter. |
| `order` | one of `LEFT_TO_RIGHT`, `RANDOM`, `CENTER_OUT` |  | PARTICLE_TEXT: order the points appear and fly off in. |
| `font` | string |  | PARTICLE_TEXT: game font id (minecraft:default, minecraft:alt, minecraft:illageralt, or one of a resource pack), or builtin for the built-in pixel font. A font without a bitmap draws with the built-in one. |
| `appear` | one of `REVEAL`, `SCATTER`, `DISSOLVE` |  | PARTICLE_TEXT: how it comes in over 'reveal' ticks: REVEAL in order, SCATTER flies together from 'scatter' blocks away, DISSOLVE in random order rising in. |
| `disappear` | one of `REVEAL`, `SCATTER`, `DISSOLVE` |  | PARTICLE_TEXT: how it goes out over the last 'dissolve' ticks: REVEAL erases in order, SCATTER flies apart, DISSOLVE drifts away. |
| `textRender` | one of `CLASSIC`, `SHARP` |  | PARTICLE_TEXT: SHARP places every point on every frame (full letters, also paused, after a seek and in exports; new texts), CLASSIC spawns particles on the ticks played (texts made before 1.4.0). |
| `textDensity` | one of `AUTO`, `LIGHT`, `NORMAL`, `DENSE`, `VERY_DENSE`, `ULTRA` |  | PARTICLE_TEXT, SHARP: particles per letter pixel side: LIGHT 1, NORMAL 2, DENSE 3, VERY_DENSE 4, ULTRA 6, AUTO from the text size and the camera distance (same in preview and export). |
| `textStyle` | one of `FILL`, `OUTLINE` |  | PARTICLE_TEXT, SHARP: FILL or OUTLINE (only the edge of the letters). |
| `color2` | string |  | PARTICLE_TEXT with minecraft:dust: #RRGGBB of the right edge (a gradient from 'color'), or none. |
| `blocks` | array of string | 0 to 16 items | ORBIT: block ids; empty takes the ground under the effect. |
| `origin` | one of `CENTER`, `EDGE` |  | COLLAPSE: the ground leaves from the CENTER or from the EDGE first. |
| `voidBehind` | boolean |  | COLLAPSE: a dark box hides the real block once its copy flew away. |
| `lightModel` | one of `OLD`, `NEW` |  | SPOT_LIGHT: colour model, NEW keeps the texture and its contrast (lights made now), OLD is the look of lights saved before 1.4.0. |
| `aim` | one of `FREE`, `POINT`, `TARGET` |  | SPOT_LIGHT: what it points at. FREE uses yaw and pitch; POINT always looks at aimPoint wherever the light is; TARGET follows aimTarget at aimPart. aim_x, aim_y, aim_z (keyable) move the aim point. |
| `aimPoint` | array of number | 3 to 3 items | SPOT_LIGHT aimed at a POINT: the point [x, y, z]. |
| `aimTarget` | string |  | SPOT_LIGHT aimed at a TARGET: recorder, actor:<id> or an entity UUID (list_entities). |
| `aimPart` | one of `HEAD`, `CHEST`, `CENTER`, `FEET` |  | SPOT_LIGHT aimed at a TARGET: the body part it looks at. |
| `x` | number | -30000000 to 30000000 | X of the light in the world. |
| `y` | number | -30000000 to 30000000 | Y of the light in the world. |
| `z` | number | -30000000 to 30000000 | Z of the light in the world. |
| `aimAt` | array of number | 3 to 3 items | add, update: turns the light toward this point [x, y, z]. |
| `aim_at` | array of number | 3 to 3 items | Deprecated: old name of 'aimAt', which takes the same value. |
| `point` | boolean |  | add, update: true for a point light (no cone), false for a 30 degree spotlight. |
| `entity` | string |  | The entity it follows (list_entities gives the ids), actor:<id>, or recorder. |
| `values` | object |  | Fixed values: yaw, pitch, cone (half angle, degrees), softness, intensity, range, shadow, flicker, beam. |
| `param` | string |  | set_key, remove_key: a parameter of the light. |
| `tick` | integer | 0 to 100000000 | set_key, remove_key: tick of the keyframe (the play head when left out). |
| `value` | number | -1000000 to 1000000 | set_key: value of the parameter at the tick. |
| `ease` | boolean |  | set_key: smooths the change that starts at this keyframe. |

## Studio

### `studio_objects` (List the studio objects)

*reads only*

Every object of the open project that has a place, a time or keys, as the editor's transform tool and timeline see it: id (type:key, stable across saves; path points and other objects without an id are keyed by their tick, so a change of time gives a new id), name, parent, position, rotation (yaw, pitch, roll in degrees, game convention), scale, what can be moved, turned or scaled (with the reason when not), time span, lock. Position is in world blocks, or an offset when 'attachedTo' is set. With 'timeline', the rows of the timeline by group with their blocks and key ticks. With 'tree', the collections of the scene tree and the order the world places are resolved in (parents first).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `types` | array, each one of `particles`, `particle_text`, `light`, `spot_light`, `orbit`, `shockwave`, `collapse`, `overlay`, `overlay_screen`, `camera`, `camera_key`, `camera_target`, `focus`, `cut`, `shot`, `actor`, `actor_key`, `actor_action`, `actor_visibility`, `equipment_change`, `skin_change`, `pose_animation`, `entity`, `marker`, `strike`, `block_override`, `world_keys`, `speed`, `image_fx`, `audio_clip`, `subtitle`, `comp_layer` |  | Only these types (ids such as particles, camera, camera_key). |
| `id` | string |  | Only this object. |
| `tick` | integer | 0 to 100000000 | Tick the values are read at (the play head when left out). |
| `timeline` | boolean |  | Also return the timeline rows. |
| `tree` | boolean |  | Also return the scene tree collections and the resolve order. |

### `studio_edit` (Move, retime, place or remove a studio object)

*changes things (refused when `readOnly` is on)*

Changes an object through the transform tool's rules. set_transform: x, y, z, yaw, pitch, roll, scale or sx/sy/sz (only what the type allows; the rest is ignored and listed; screen overlays and subtitles: x, y are shares of the frame, roll turns a screen overlay, scale is a subtitle's text size), keyMode at_tick (the key at the tick, made when missing), current_key (the key in effect at the tick, no new key) or shift_all (the whole animation). set_range: start, end, fadeIn, fadeOut in ticks (keys inside move with the start). create: a new object of a placeable type at an explicit x, y, z (screen overlays: x, y from 0 to 1) and tick, without moving any view; camera_target gives 'camera' (else the selected camera) a target cube the camera keeps aimed at. remove, duplicate, lock, unlock. attach: a camera_target follows 'entity' (UUID or actor:<id>), keeping its place; detach: it stays where it is now. Scene tree: set_parent makes 'id' follow 'parent' (left out: it stops following; with 'part' it rides that body part of an actor), keeping its world place at 'tick' (its keys all move by the same amount); loops are refused. set_collection puts 'id' (an object or collection:<id>) in 'collection' (left out: the top). new_collection makes one named 'name' inside 'collection'; rename_collection; hide, show, lock, unlock act on an object or a collection (editor views only, never the film); solo, unsolo on a collection; remove of collection:<id> keeps its objects. A locked object refuses every change. The recording itself is never changed: recorded entities move by an offset.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `set_transform`, `set_range`, `create`, `remove`, `duplicate`, `lock`, `unlock`, `attach`, `detach`, `set_parent`, `set_collection`, `new_collection`, `rename_collection`, `hide`, `show`, `solo`, `unsolo` | required | What to do. |
| `id` | string |  | Object id from studio_objects (all actions but create). |
| `camera` | string |  | create camera_target: id or name of the still or path camera (the selected one when left out). |
| `parent` | string |  | set_parent: id of the object to follow (left out: stop following). |
| `part` | string |  | set_parent: a model part of the parent actor to ride, turning with it (right_hand, left_hand, head, body, right_foot..., any part of its pose skeleton); the actor must be drawn at the play head. |
| `collection` | string |  | set_collection, new_collection: collection id (left out: the top). |
| `name` | string |  | new_collection, rename_collection: the name. |
| `entity` | string |  | attach: the entity (UUID or actor:<id>, see list_entities) the camera target follows. |
| `type` | one of `particles`, `particle_text`, `light`, `spot_light`, `orbit`, `shockwave`, `collapse`, `overlay`, `overlay_screen`, `camera`, `camera_key`, `camera_target`, `focus`, `actor`, `marker`, `strike` |  | create: the type to place. |
| `x` | number | -30000000 to 30000000 | X (world blocks, screen share for screen overlays). |
| `y` | number | -30000000 to 30000000 | Y. |
| `z` | number | -30000000 to 30000000 | Z. |
| `yaw` | number | -100000 to 100000 | Yaw in degrees. |
| `pitch` | number | -90 to 90 | Pitch in degrees. |
| `roll` | number | -100000 to 100000 | Roll in degrees. |
| `scale` | number | 0.001 to 10000 | Uniform scale or size. |
| `sx` | number | 0.001 to 10000 | Scale or size on X. |
| `sy` | number | 0.001 to 10000 | Scale or size on Y. |
| `sz` | number | 0.001 to 10000 | Scale or size on Z. |
| `keyMode` | one of `at_tick`, `current_key`, `shift_all` | default `"at_tick"` | set_transform on an animated object. |
| `key_mode` | one of `at_tick`, `current_key`, `shift_all` | default `"at_tick"` | Deprecated: old name of 'keyMode', which takes the same value. |
| `tick` | integer | 0 to 100000000 | Tick of the change (the play head when left out). |
| `start` | integer | 0 to 100000000 | set_range: first tick. |
| `end` | integer | 0 to 100000000 | set_range: last tick. |
| `fadeIn` | integer | 0 to 100000000 | set_range: fade in, ticks. |
| `fadeOut` | integer | 0 to 100000000 | set_range: fade out, ticks. |
| `fade_in` | integer | 0 to 100000000 | Deprecated: old name of 'fadeIn', which takes the same value. |
| `fade_out` | integer | 0 to 100000000 | Deprecated: old name of 'fadeOut', which takes the same value. |

### `camera_view` (Look through a camera, lock it to the view)

*changes things (refused when `readOnly` is on)*

The editor's camera view. enter: the editor shows what a camera sees (the camera is not changed); leave: back to the editor's view as it was; lock: moving the editor's view moves the camera (a still camera takes the view's place, a path camera gets a key at the play head; follow cameras refuse), shown by a banner, one undo step at unlock; unlock; state: read only. Needs the replay editor open.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `state`, `enter`, `leave`, `lock`, `unlock` | default `"state"` | What to do. |
| `camera` | string |  | enter or lock: id or name of the camera (the chosen one when left out). |

## Comp

### `list_compositions` (List the compositions)

*reads only*

The compositions of the Edit and effects tab: id, name, size, length, which one draws over the film (filmComposition), and each layer from the top of the stack down with its type, time span, transform, values and effects.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `id` | string |  | Only this composition (id or exact name). |

### `edit_composition` (Add, change or remove a composition)

*changes things (refused when `readOnly` is on)*

add: a composition (the export's size and the replay's length unless given); the first one of a project starts with the game picture as its bottom layer and draws over the film. update: name, size, length, background, or film true/false (draw it over the film, or show the film as filmed). duplicate: a copy just after it. remove: the composition (layers of other compositions that showed it report it missing).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `duplicate`, `remove` | required | add, update, duplicate or remove. |
| `id` | string |  | update, duplicate, remove: id or exact name of the composition. |
| `film` | boolean |  | add, update: draw this composition over the film (false: the film shows as filmed). |
| `name` | string |  | Name shown in the tab. |
| `width` | integer | 16 to 8192 | Width in pixels. |
| `height` | integer | 16 to 8192 | Height in pixels. |
| `length` | integer | 1 to 100000000 | Length in ticks. |
| `background` | string |  | Colour #RRGGBB under the layers. |

### `edit_comp_layer` (Add, change, move or remove a layer)

*changes things (refused when `readOnly` is on)*

Layers of a composition, top of the stack first: the game picture, solids, shapes, texts, adjustment layers (their effects change everything below) and other compositions. Values of a property that already has keys are written as a key at the tick, as in the tab; key true starts the keys.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `move`, `remove` | required | add, update, move or remove. |
| `composition` | string |  | Id or exact name of the composition (the film's when left out). |
| `id` | string |  | update, move, remove: id or exact name of the layer. |
| `type` | one of `GAME`, `TEXT`, `SHAPE`, `SOLID`, `ADJUSTMENT`, `COMPOSITION` |  | add: the layer type. |
| `index` | integer | 0 to 10000 | add, move: place in the stack, 0 = top (add: top when left out). |
| `tick` | integer | 0 to 100000000 | Tick a keyed value is written at (the play head when left out). |
| `key` | boolean |  | Writes the values given as keys at the tick, animating them. |
| `name` | string |  | Name shown in the list. |
| `visible` | boolean |  | Off hides the layer. |
| `locked` | boolean |  | A locked layer refuses changes in the tab. |
| `solo` | boolean |  | Only solo layers show while one is solo. |
| `in` | integer | 0 to 100000000 | First tick shown. |
| `out` | integer | -1 to 100000000 | Tick after the last one shown, -1 for the end of the composition. |
| `blend` | one of `NORMAL`, `DARKEN`, `MULTIPLY`, `COLOR_BURN`, `LINEAR_BURN`, `LIGHTEN`, `SCREEN`, `COLOR_DODGE`, `ADD`, `OVERLAY`, `SOFT_LIGHT`, `HARD_LIGHT`, `DIFFERENCE`, `EXCLUSION`, `SUBTRACT`, `DIVIDE`, `HUE`, `SATURATION`, `COLOR`, `LUMINOSITY` |  | How it mixes with the layers below. |
| `color` | string |  | Solid and shape layers: colour #RRGGBB. |
| `width` | integer | 1 to 8192 | Solid and shape layers: width in pixels. |
| `height` | integer | 1 to 8192 | Solid and shape layers: height in pixels. |
| `shape` | one of `RECTANGLE`, `ELLIPSE`, `POLYGON`, `STAR` |  | Shape layers: RECTANGLE, ELLIPSE, POLYGON or STAR. |
| `text` | string |  | Text layers: the text; \n starts a new line. |
| `source` | string |  | Composition layers: id of the composition shown. |
| `opacity` | number | 0 to 1 | Opacity, 0 to 1. |
| `x` | number | -8192 to 16384 | Position of the layer's anchor across the composition, pixels. |
| `y` | number | -8192 to 16384 | Position of the layer's anchor down the composition, pixels. |
| `scale` | number | 0.01 to 10 | Scale, 1 = its own size. |
| `rotation` | number | -3600 to 3600 | Rotation in degrees. |
| `textSize` | number | 4 to 1000 | Text layers: size of the text, pixels. |
| `strokeWidth` | number | 0 to 200 | Shape layers: width of the outline, pixels (0 = none). |

### `edit_comp_effect` (Add, change, move or remove an effect of a layer)

*changes things (refused when `readOnly` is on)*

Effects of a layer run in order, top first. add: an effect with its default values. update: enabled, or params as {name: value} (each effect's names and ranges are in its list of types: 23 types, such as BLUR radius, GLOW threshold/radius/intensity, HUE_SATURATION hue/saturation/lightness). Values of a keyed parameter go in as a key at the tick.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `move`, `remove` | required | add, update, move or remove. |
| `composition` | string |  | Id or exact name of the composition (the film's when left out). |
| `layer` | string | required | Id or exact name of the layer. |
| `type` | one of `BLUR`, `DIRECTIONAL_BLUR`, `ZOOM_BLUR`, `GLOW`, `DROP_SHADOW`, `CHROMA_KEY`, `EXPOSURE`, `BRIGHTNESS_CONTRAST`, `HUE_SATURATION`, `LEVELS`, `COLOR_BALANCE`, `VIBRANCE`, `INVERT`, `THRESHOLD`, `TINT`, `NOISE`, `GLITCH`, `WAVE`, `BULGE`, `TWIRL`, `OFFSET`, `CHROMATIC`, `VIGNETTE` |  | add: the effect type. |
| `index` | integer | 0 to 1000 | update, move, remove: the effect's place in the layer's list, 0 = first. |
| `to` | integer | 0 to 1000 | move: its new place. |
| `enabled` | boolean |  | add, update: off keeps the effect without applying it. |
| `params` | object |  | add, update: values by parameter name. |
| `tick` | integer | 0 to 100000000 | Tick a keyed value is written at (the play head when left out). |
| `key` | boolean |  | Writes the values given as keys at the tick. |

## Timeline

### `timeline_tracks` (Read the timeline)

*reads only*

Every track of the editor's full timeline, by group in display order (empty groups left out): each row (one per object) with its blocks (id, type, name, start, end, fades, instant), its key objects (camera path points, actor keys: id and tick, movable with timeline_edit move), the keys of each animated setting (tick, value, smooth) and a warning when the row needs a look (hidden, after the end of the film, overlapping blocks). Each group gives a summary: blocks, keys, first and last tick. Ids are those of studio_objects and studio_edit.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `groups` | array, each one of `shots`, `actors`, `animations`, `lights`, `scene_fx`, `image_fx`, `layers`, `texts`, `subtitles`, `sound`, `ambience`, `speed`, `markers` |  | Only these groups. |
| `row` | string |  | Only the row of this object id. |
| `values` | boolean | default `true` | Also give the keys of every animated setting with their values (default true). |

### `timeline_edit` (Edit blocks and keys on the timeline)

*changes things (refused when `readOnly` is on)*

The timeline's own edits, one undo step per call. Blocks: move (ids, delta: several blocks or key objects together, none before tick 0, keys inside follow), set_range (id, start, end, fadeIn, fadeOut; an edge moved keeps the keys inside in place, or stretches them with stretchKeys), split (id, tick), same_length (id = the reference, ids = the others), whole_film (id). Keys of an animated setting of the object id (param, every setting when left out) on the given ticks: move_keys (delta), stretch_keys (factor around pivot, default the first chosen key), align_keys (tick), smooth_keys, straight_keys, delete_keys. Duplicate, remove, lock and unlock are in studio_edit.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `move`, `set_range`, `split`, `same_length`, `whole_film`, `move_keys`, `stretch_keys`, `align_keys`, `smooth_keys`, `straight_keys`, `delete_keys` | required | What to do. |
| `id` | string |  | Object id (timeline_tracks, studio_objects). |
| `ids` | array of string | 0 to 500 items | move: the blocks or key objects; same_length: the blocks to change. |
| `delta` | integer | -100000000 to 100000000 | move, move_keys: ticks to add (negative goes earlier). |
| `start` | integer | 0 to 100000000 | set_range: first tick. |
| `end` | integer | 0 to 100000000 | set_range: last tick. |
| `fadeIn` | integer | 0 to 100000000 | set_range: fade in, ticks. |
| `fadeOut` | integer | 0 to 100000000 | set_range: fade out, ticks. |
| `stretchKeys` | boolean |  | set_range: stretch the keys inside with the block instead of keeping them. |
| `fade_in` | integer | 0 to 100000000 | Deprecated: old name of 'fadeIn', which takes the same value. |
| `fade_out` | integer | 0 to 100000000 | Deprecated: old name of 'fadeOut', which takes the same value. |
| `stretch_keys` | boolean |  | Deprecated: old name of 'stretchKeys', which takes the same value. |
| `tick` | integer | 0 to 100000000 | split: where; align_keys: the tick every chosen key goes to. |
| `param` | string |  | Key actions: the animated setting (timeline_tracks lists them). |
| `ticks` | array of integer | 1 to 10000 items | Key actions: the ticks of the chosen keys. |
| `factor` | number | 0.01 to 100 | stretch_keys: 2 doubles the spacing, 0.5 halves it. |
| `pivot` | integer | 0 to 100000000 | stretch_keys: the tick that stays. |

## Project

### `replace_project` (Replace the whole edit)

*changes things (refused when `readOnly` is on)*

Puts a complete project in place of the edit of the open replay, in one change: undo brings the old edit back in one step. The project is the project.json form (get_project detail=raw gives the current one): a section left out becomes empty or its default, nothing of the old edit is kept. All of it is checked first and nothing changes when anything is wrong: unknown fields, unreadable values, camera ids given twice, cuts naming a camera that is not there, ticks outside the replay, entries the project would drop. The answer counts each section before and after. dryRun checks and counts without replacing.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `project` | object | required | The whole project, as project.json stores it. |
| `dryRun` | boolean | default `false` | Only check the project and give the counts; the edit stays as it is. |

## Recordings

### `start_recording` (Start recording)

*changes things (refused when `readOnly` is on)*

Starts recording the world the player is in, as the record key does; with 'minutes' the recording stops by itself, as the timed recording key does. Refused while a replay is open or a recording runs.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `minutes` | integer | 1 to 600 | Stops by itself after this many minutes; until stop_recording when left out. |

### `stop_recording` (Stop recording)

*changes things (refused when `readOnly` is on)*

Stops the running recording and writes it as a saved replay, as the record key does. With 'name' the replay is named at once (never over another replay: a taken name gets (2)).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string |  | A name for the replay (64 characters at most), as the naming window gives it; left out, the naming window comes up for the player as when they press the key (when the settings ask for it). |

### `save_instant_replay` (Save the last minutes)

*changes things (refused when `readOnly` is on)*

Saves the last minutes kept in memory as a replay, as the instant replay key does; needs the instant replay setting on (get_state tells). The recording keeps going.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string |  | A name for the replay (64 characters at most), as the naming window gives it; left out, the naming window comes up for the player as when they press the key (when the settings ask for it). |

### `rename_replay` (Rename a replay)

*changes things (refused when `readOnly` is on)*

Renames a saved replay, as the replay list does: its name and, when it can, its folder, so its id may change (the answer gives the new one). Never over another replay. Refused while it is open, recorded or being renamed.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `replay` | string | required | Id of the saved replay (list_replays gives them). |
| `name` | string | required | The new name, 64 characters at most. |

### `delete_replay` (Delete a replay)

*deletes files (needs `allowDestructive`)*

Deletes a saved replay for good, its recording and its edit, as the replay list does. Refused unless the player switched on 'Allow deleting files' in the MCP settings, and while the replay is open or recorded. There is no undo.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `replay` | string | required | Id of the saved replay (list_replays gives them). |

## Exports

### `start_export` (Export a video)

*changes things (refused when `readOnly` is on)*

Starts a video export of the open replay as the export screen does: the project's camera path and cuts with every effect, overlay and sound, into the export folder. The range is the cut track, else the storyboard's shots on their selected takes (when they follow each other in this replay), else the keyframes of the selected camera, unless from and to are given. Settings left out are the player's export settings (which this never changes). The file never overwrites another: a taken name gets _2. The export runs on; get_export follows it, cancel_export stops it. Needs FFmpeg for an MP4.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `from` | integer | 0 to 100000000 | First tick exported. |
| `to` | integer | 1 to 100000000 | Last tick exported. |
| `name` | string |  | File name before the range and the extension; the replay's name when left out. |
| `fps` | integer | 10 to 240 | Frames per second, 10 to 240. |
| `quality` | integer | 0 to 51 | x264 quality factor (CRF), 0 to 51, lower is better (18 is visually lossless). |
| `resolution` | one of `WINDOW`, `HD_720`, `FULL_HD_1080`, `QHD_1440`, `UHD_2160` |  | Size: WINDOW keeps the window's, the others render at that size. |
| `width` | integer | 16 to 7680 | Exact width in pixels, with height (replaces resolution). |
| `height` | integer | 16 to 7680 | Exact height in pixels, with width. |
| `aspect` | string |  | Picture format: SCREEN (the window's shape, or 16:9 at a chosen resolution), WIDE (16:9), VERTICAL (9:16, short vertical videos), SQUARE (1:1), PORTRAIT (4:5), CINEMA (21:9) or FREE (width and height given; a format with a ratio also takes a width and height of its shape); the ratio itself ("9:16") works too. The short side comes from the resolution, or the window. The player's setting when left out. |
| `maxSizeMb` | number | 0 to 100000 | Largest MP4 file in megabytes (10^6 bytes), sound included: the video rate is capped to fit, the sound lowered when the budget is tight. 0 for no limit. Refused when the limit is too small for a watchable picture at this size and length (the answer gives the least size that works). The player's setting when left out. |
| `format` | one of `mp4`, `png`, `wav` | default `"mp4"` | mp4 (default), png for a folder of PNG frames with the sound as a WAV, or wav for the sound alone (the range is still played through for the camera, no picture is written). |
| `rangeInName` | boolean |  | Ends the file name with the range it holds (the player's setting when left out). |
| `settleOnCuts` | boolean |  | After a cut to another camera or a camera jump, the export clock waits until the chunks around the new view are built, so the shot never starts on missing terrain (the player's setting when left out, on by default). The video keeps its exact length. |
| `transparent` | boolean |  | png only: clears the background to transparent (RGBA PNG, straight alpha), for keying without a green screen. The player's setting when left out. |
| `background` | one of `SKY`, `SKY_AND_WORLD` |  | What a transparent export removes: SKY (sky and clouds) or SKY_AND_WORLD (only entities, actors and what they hold stay). |
| `motionBlur` | number | 0 to 1 | Motion blur: fraction of a frame the shutter stays open, 0 (off) to 1; 0.5 is the film look. The player's setting when left out. |
| `blurSamples` | integer | 2 to 16 | Sub-frames rendered and averaged per frame with motion blur, 2 to 16. |
| `keepLiveSound` | boolean |  | The sounds playing in the game when the export starts go on instead of being stopped (music of other mods). Only what the player hears: the video's sound is built from the replay either way. The player's setting when left out, off by default. |
| `extractFades` | boolean |  | For a range that is only part of the film: true fades in and out at the ends of the range, false keeps the project's fades where the film starts and ends, so the video is exactly that part of the film. The player's setting when left out, true by default. |
| `reuseParts` | boolean |  | mp4 only: parts of an earlier export of the same range and settings whose shots did not change are taken instead of rendered again (exports longer than resumeSeconds, in parts of that length); the parts of this one are kept for the next. get_export gives partsReused. The player's setting when left out, off by default. |
| `loudness` | number | -30 to -9 | Integrated loudness of the sound in LUFS, -30 to -9 (-14 for most video sites), for this export only; the project's target (set_audio_mix loudness, the Audio tab) when left out. |
| `queue` | boolean | default `false` | Puts the export at the end of the export queue instead of starting it now: it starts once the exports before it are done, while this replay is open. get_export_queue follows it, cancel_queued_export takes it back. |

### `get_export_queue` (Export queue)

*reads only*

The exports waiting in the export queue, in the order they run (one at a time): id, video or sequence, name, replay, range, state (WAITING, RUNNING, DONE, FAILED, CANCELLED, INTERRUPTED), percent of the running one, and the file written or why it failed. After a restart the queue comes back paused: the player resumes it from the export screen. A video waits until its replay is open.

No arguments.

### `cancel_queued_export` (Cancel a queued export)

*changes things (refused when `readOnly` is on)*

Takes a waiting export out of the queue (it is marked cancelled), or stops the queued export running now as cancel_export does, its unfinished files removed.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `id` | integer | required, 1 to 2147483647 | Id of the export in get_export_queue. |

### `get_export` (Export progress)

*reads only*

How the video export goes: running or not, file, range, frames written of how many, percent, time spent and left, and how the last export ended (written, failed or cancelled). After the last frame (active false, percent 100) the export is still finishing: parts are joined and the sound added. Only done true means the file is complete; soundMissing tells it was written without its sound. With 'wait' the answer comes once the export is done or the wait ran out. Also gives the file's width and height, its size so far (bytes) and, under a size limit, the limit and the video rate cap.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `wait` | boolean | default `false` | Answer once the export is done (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 25, default `25` | Longest wait with 'wait', in seconds. |

### `get_export_settings` (Export settings)

*reads only*

The player's export settings as the export screen leaves them (format, size, frame rate, quality, size limit, transparency, motion blur...), the size of the file they give in this window, and the size each picture format would give. Changes nothing: start_export takes any of them as arguments for one export.

No arguments.

### `render_export_frame` (Render a frame at export size)

*changes things (refused when `readOnly` is on)*

Draws the frame of a tick the way the video export does, at the file's final size (the player's export settings, or the format and size given), and saves it as a PNG in the export folder: the full-size control picture render_frame cannot give (it stops at 1280x720). Returns the file's name and path, its size, and a smaller JPEG copy to look at.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |
| `aspect` | string |  | Picture format: SCREEN (the window's shape, or 16:9 at a chosen resolution), WIDE (16:9), VERTICAL (9:16, short vertical videos), SQUARE (1:1), PORTRAIT (4:5), CINEMA (21:9) or FREE (width and height given; a format with a ratio also takes a width and height of its shape); the ratio itself ("9:16") works too. The short side comes from the resolution, or the window. |
| `resolution` | one of `WINDOW`, `HD_720`, `FULL_HD_1080`, `QHD_1440`, `UHD_2160` |  | Size as in start_export. |
| `width` | integer | 16 to 7680 | Exact width in pixels, with height. |
| `height` | integer | 16 to 7680 | Exact height in pixels, with width. |
| `name` | string |  | File name before _frame_<tick>.png; the replay's name when left out. |
| `previewWidth` | integer | 64 to 1280, default `640` | Width of the JPEG copy returned (the height follows). |

### `cancel_export` (Cancel the export)

*changes things (refused when `readOnly` is on)*

Stops the running video export, as Escape does (a sequence export stops as a whole, as cancel_sequence does); its unfinished files (video, parts, subtitles, log) are removed and the replay goes back to where it was. get_export then says cancelled.

No arguments.

### `list_exports` (Exported videos)

*reads only*

The files of the export folder, newest first: videos, PNG frame folders, stills and sounds, with their size and date; then the exports a crash interrupted (interrupted), which resume_export goes on with and discard_export throws away.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `limit` | integer | 1 to 500, default `50` | Most files given. |
| `offset` | integer | 0 to 1000000, default `0` | Files skipped first. |

### `delete_export` (Delete an exported file)

*deletes files (needs `allowDestructive`)*

Deletes an exported video, PNG frame folder or still for good. Refused unless the player switched on 'Allow deleting files' in the MCP settings, and for the export running now. There is no undo.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `file` | string | required | Name of the file or folder, as list_exports gives it. |

### `resume_export` (Resume an interrupted export)

*changes things (refused when `readOnly` is on)*

Goes on with an export a crash interrupted (list_exports gives them under interrupted): opens its replay when needed and renders from its last resume point, with the settings it started with; the parts are joined and the sound added at the end. Refused when the replay or the project changed since. get_export follows it.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `file` | string | required | File name of the interrupted export, as list_exports gives it under interrupted. |

### `discard_export` (Discard an interrupted export)

*deletes files (needs `allowDestructive`)*

Throws an interrupted export away for good: its parts folder and, for a PNG sequence, the frames written so far. Refused unless the player switched on 'Allow deleting files' in the MCP settings. There is no undo.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `file` | string | required | File name of the interrupted export, as list_exports gives it under interrupted. |

## Framing

### `get_framing` (Framings of the formats)

*reads only*

How the project frames its other picture formats: the master shape the camera is set for (16:9 unless changed) and, for each framed format, the place of its window across the master picture (-1 left edge, 0 middle, 1 right edge), its keys and the subject it follows. A format without a framing is the middle of the master picture.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 1073741823 | Gives each format's keyed place at this tick (before any subject). |

### `set_framing` (Frame a picture format)

*changes things (refused when `readOnly` is on)*

Frames a format narrower than the master picture (9:16, 4:5, 1:1 from a 16:9 film) so one project exports to several formats: set places its window (offset -1 to 1 across the master picture), follows a subject (follow: 'camera' for the target of the camera shown, an actor's name or id, an entity UUID or ref, or '' for none: the window keeps the subject in its middle, offset then shifts it) or changes the master shape; set_key, remove_key, clear_keys animate the place; remove drops the format's framing. The picture slides, it is never stretched. Export each format with start_export aspect, one after the other.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `aspect` | string | required | The framed format: VERTICAL, SQUARE, PORTRAIT or a ratio such as "9:16". |
| `action` | one of `set`, `set_key`, `remove_key`, `clear_keys`, `remove` | default `"set"` | set (default), set_key, remove_key, clear_keys or remove. |
| `offset` | number | -1 to 1 | set, set_key: place of the window, -1 (left edge) to 1 (right edge). |
| `tick` | integer | 0 to 1073741823 | set_key, remove_key: the tick (the play head when left out). |
| `ease` | boolean |  | set_key: eases into this key (true by default); false moves at an even speed. |
| `follow` | string |  | set: 'camera', an actor's name or id (actor:<id>), an entity UUID or ref, or '' to follow nothing. |
| `master` | string |  | set: shape the camera is set for, "16:9" by default. |

## Import

### `import_replay` (Import a Replay Mod file)

*changes things (refused when `readOnly` is on)*

Imports a Replay Mod recording (.mcpr) made on this game version as a new saved replay (never over another one), as the Import button of the replay list does. A recording of another game version is refused (packets differ between versions). The answer gives the new replay id and the import report: packets kept, packets left out by phase and name, unknown packets, warnings.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `path` | string | required | Path of the .mcpr file; a relative path is read from Replay Mod's folder (replay_recordings in the game folder). |

## Many answers in one call

### `ground_height` (Ground over an area)

*reads only*

The ground of every sampled column of an area at a tick: the height of the highest block that counts as ground, the height of its top face (a slab is half a block) and its id. Give a square with x, z and radius, or a rectangle with x0, z0, x1, z1; step picks one column every so many blocks. Plants (grass, flowers, crops) are passed by default, leaves and liquids count as ground unless ignoreLeaves or ignoreLiquid. belowY gives the ground under a height instead of the highest (the floor under an arch, a roof or a cave ceiling). At most 4096 columns per call. Rows are [x, z, y, surface, block] with block an index into 'blocks'; a column whose chunk is not loaded is [x, z, null].

| Argument | Type | Limits | Description |
|---|---|---|---|
| `x` | integer | -30000000 to 30000000 | X of the centre of a square (with z and radius). |
| `z` | integer | -30000000 to 30000000 | Z of the centre of a square. |
| `radius` | integer | 0 to 512 | Half the side of the square in blocks. |
| `x0` | integer | -30000000 to 30000000 | X of one corner of a rectangle (with z0, x1, z1). |
| `z0` | integer | -30000000 to 30000000 | Z of that corner. |
| `x1` | integer | -30000000 to 30000000 | X of the opposite corner. |
| `z1` | integer | -30000000 to 30000000 | Z of the opposite corner. |
| `step` | integer | 1 to 64, default `1` | Blocks between two sampled columns. |
| `tick` | integer | 0 to 100000000 | Tick of the world to look at (20 per second). The play head when left out; another tick is reached by jumping there and back, unseen by the player. |
| `ignorePlants` | boolean | default `true` | Pass grass, flowers, saplings and crops. |
| `ignoreLeaves` | boolean | default `false` | Pass leaves. |
| `ignoreLiquid` | boolean | default `false` | Pass water and lava (the ground is then under them). |
| `belowY` | integer | -4096 to 4096 | Only blocks lower than this height count: the highest ground under it (the top of the column when left out). |

### `check_camera_path` (Check a camera path)

*reads only*

Where a camera path goes through blocks: samples the path every 'step' ticks and returns the stretches (spans) where the camera touches solid blocks, plants, leaves, liquid or other blocks, with their ticks, the first block touched, how many blocks and where the camera is. camera is a camera id or name, or 'project' for the view the video shows (the storyboard's shots on their selected takes, each span naming its shot, else cuts and blends; a hard cut is a jump, not a passage). The world is the one of 'tick' (the play head by default): blocks that change later are not seen. The editor shows the same check on the path of the selected camera.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `camera` | string |  | Id or name of a camera of the project, or 'project' (default): the view the video shows. |
| `from` | integer | 0 to 100000000 | First tick checked (the camera's first keyframe when left out; the first shot's start for a storyboard film, 0 for the project view with cuts). |
| `to` | integer | 0 to 100000000 | Last tick checked (the camera's last keyframe when left out; the last shot's end for a storyboard film, the end of the replay for the project view with cuts). |
| `step` | number | 0.05 to 5 | Ticks between two samples of the path, 0.05 to 5 (default 0.25). |
| `radius` | number | 0 to 0.45 | Radius of the camera in blocks, 0 to 0.45 (default 0.15). |
| `ignoreLiquid` | boolean | default `false` | Do not report water and lava. |
| `maxSpans` | integer | 1 to 256, default `64` | Most spans given. |
| `tick` | integer | 0 to 100000000 | Tick of the world to look at (20 per second). The play head when left out; another tick is reached by jumping there and back, unseen by the player. |

### `render_frames` (Render several frames)

*reads only*

Draws the frames of several ticks of the open replay, like render_frame with the same camera, size, format and warmup for all of them, and returns the pictures in the order the ticks were given. The frames are drawn in tick order in one pass forward through the replay, so asking for many frames costs far less than many render_frame calls; the play head is put back once at the end. Give the ticks as a list, or a stretch with from, to and every. A call draws at most 16 frames and 8 MB of pictures; the rest comes in pages: the answer gives 'remaining' (call again with ticks=remaining) or 'nextFrom' (call again with from=nextFrom, same to and every). A frame that fails gives its error and the others still come.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `ticks` | array of integer | 1 to 1000 items | Ticks to draw, in the order the pictures should come back (at most 1000; 16 are drawn per call). |
| `from` | integer | 0 to 100000000 | Instead of ticks: first tick of a stretch to draw (with to). |
| `to` | integer | 0 to 100000000 | Last tick of the stretch. |
| `every` | integer | 1 to 100000000, default `20` | Ticks between two frames of the stretch. |
| `camera` | one of `auto`, `project`, `current`, `free` |  | auto: for a video frame the project's camera when it has one, else the current view; for ui=true the current view. project: the camera the film shows at that tick (the storyboard shot's camera, else the cut track or the selected camera). current: the view the window shows now. free: the camera given by x, y, z, yaw, pitch, roll and fov (chosen by itself when x, y and z are given). |
| `x` | number | -30000000 to 30000000 | Eye X of a free camera. |
| `y` | number | -30000000 to 30000000 | Eye Y of a free camera. |
| `z` | number | -30000000 to 30000000 | Eye Z of a free camera. |
| `yaw` | number | -3600 to 3600 | Yaw of a free camera in degrees: 0 looks south (+Z), 90 west (-X), 180 north, -90 east. |
| `pitch` | number | -90 to 90 | Pitch of a free camera in degrees: positive looks down, 90 straight down. |
| `roll` | number | -180 to 180 | Roll of a free camera in degrees. |
| `fov` | number | 1 to 170 | Vertical field of view of a free camera in degrees (the game's setting when left out). |
| `width` | integer | 1 to 100000 | Width in pixels (64 to 1280). Left out, it follows the window's shape from the height, or is 640 when both are left out. |
| `height` | integer | 1 to 100000 | Height in pixels (64 to 1280). |
| `format` | one of `jpeg`, `png` | default `"jpeg"` | jpeg (small) or png (exact). |
| `quality` | integer | 1 to 100, default `80` | JPEG quality, 1 to 100. |
| `effects` | string |  | Whose camera effects (exposure, grade, depth of field...) a video frame wears, on top of the global ones: cut (the camera the film shows at that tick, the default, whatever camera draws the frame), none (global effects only), or the id or exact name of a camera of the project. Not for ui=true. |
| `warmup` | integer | 0 to 1200 | Frames drawn at least before each capture, then it waits for the chunks (as render_frame). 0 captures at once. |

### `scene_state` (State of the scene)

*reads only*

The scene at one tick in a single answer: the shot and the camera the video shows there, the recording player (place, height above the ground under it), every actor (place, facing, pose, the action it plays, its feet against the ground, whether the video's camera sees it), the people and mobs in view, the cameras of the project, and 'problems': what a viewer would notice at that tick (check_film's kinds that one look can see), each with what to change. Each actor also lists in 'keyIssues' its keyframes whose feet are off the ground or out of the frame, with the value that fixes it. Changes nothing. Examples: {} for the play head, {"tick": 1200}.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |

## Film

### `check_film` (Check the film)

*reads only*

Looks over every shot of the film before an export and lists what a viewer would notice: two players wearing the same skin (same_skin), something inside a head (in_head), the camera inside a block (camera_in_block) or an entity (camera_in_entity), the entity the camera follows or aims at hidden behind blocks (subject_hidden), two people passing through each other (overlap), feet sunk in the ground (feet_in_ground), an actor standing still on empty air (feet_in_air), a person, mob or actor popping up (appears) or disappearing (vanishes) in view in the middle of a shot, a block change starting or ending inside a shot (block_changes), no terrain around the camera (missing_terrain). The shots are those of the storyboard, else the stretches between cuts, else the selected camera's path; each is looked at on its start, middle and end and every 'every' ticks; camera_in_block (a door, pane or slab counts by its shape) and subject_hidden also follow every frame in between, up to the shot's last one, and an issue found between two looks is given at the later one. Each issue gives its shot, its first and last tick seen and a hint. Changes nothing; the play head is put back.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `every` | integer | 2 to 200, default `10` | Ticks between two looks inside a shot (default 10); raised by itself past 240 looks in all. |

### `contact_sheet` (Contact sheet of the film)

*reads only*

One picture of the whole film to review it at a glance: a row per shot (the same shots as check_film) with its first, middle and last frame, or with frames 'one' (the default past 16 shots) a grid of one middle frame per shot, each labelled with the shot's number, name and time, drawn from the shot's own camera. At most 16 shots with three frames, 48 with one; nextShot says where the next sheet starts. tiles lists where each frame sits on the picture and its tick. Changes nothing; the play head is put back.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `frames` | one of `auto`, `three`, `one` | default `"auto"` | three: start, middle and end of each shot; one: the middle frame of each shot in a grid, for a long film; auto: three up to 16 shots, else one. |
| `columns` | integer | 1 to 8, default `6` | Frames to a row with frames 'one'. |
| `firstShot` | integer | 0 to 100000, default `0` | Index of the first shot on the sheet (0 = the first), to see the shots past one sheet. |
| `width` | integer | 120 to 320, default `240` | Width of one frame in pixels (120 to 320); the height follows the window's shape. |
| `format` | one of `jpeg`, `png` | default `"jpeg"` | jpeg (small) or png (exact). |
| `quality` | integer | 1 to 100, default `80` | JPEG quality, 1 to 100. |
| `warmup` | integer | 0 to 1200 | Frames drawn at least before each capture, then it waits for the chunks (as render_frame). 0 captures at once. |

## Editor view

### `set_editor_view` (Editor view)

*changes things (refused when `readOnly` is on)*

Switches what the editor draws over the replay and what the replay shows: showPath (camera paths and gizmos, with their collision warnings), showMarkers (markers in the world) and projectHidesRecorder (the recording player is not drawn, on in projects made since 1.4.3), saved in the project and undoable; hideRecorder hides the recording player for this session only, without changing the project (scene jobs hide it by default). Only the two recorder switches show in video frames.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `showPath` | boolean |  | Draw the camera paths in the editor. |
| `showMarkers` | boolean |  | Draw the markers in the world. |
| `projectHidesRecorder` | boolean |  | Hide the recording player in the project (frames and exports included). |
| `hideRecorder` | boolean |  | Hide the recording player for this session (frames and exports included). |

### `set_workspace` (Editor workspace)

*changes things (refused when `readOnly` is on)*

Shows a workspace of the replay editor, as the bar at its top does: ALL (every tab), SCENE (cameras, actors, entities, world, scene tree, scene effects, markers), ANIMATION (opens pose mode on the selected actor or entity), EDIT (compositions, shots, texts, sound, effects, export) or IMAGE (opens photo mode). The selection and the play head stay. mode sets the simple or advanced mode of that workspace, each one keeps its own. Only the editor's layout changes, saved in the client settings, never in the project. Pose or photo mode is left first. With the editor closed the choice is stored and the editor opens on it, without opening pose or photo mode. Answers the workspace, its mode, the tabs of the sidebar and the screen shown (editor, pose, photo or closed).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `workspace` | one of `ALL`, `SCENE`, `ANIMATION`, `EDIT`, `IMAGE` | required | Workspace to show. |
| `mode` | one of `SIMPLE`, `ADVANCED` |  | Mode of that workspace (left out: the one it had). |

## Music and sequences

### `detect_beats` (Detect the beats of music)

*changes things (refused when `readOnly` is on)*

Finds the tempo (BPM), the beats and the bars (4/4) of an audio clip of the open replay, or of a file of the audio folder. For a clip, the beats are kept on it as a beat grid (saved in project.json, drawn on the timeline, used by snap=beat|bar of edit_cut and edit_camera_keyframe) and given as replay ticks, following the clip's start, trim, speed and loop. For a file, they are ticks from the start of the file (20 per second). Decoding and analysis take a few seconds for a song.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `clip` | string |  | Id of an audio clip of the open replay (get_project section=audio gives them). |
| `file` | string |  | Name of a file of the audio folder (list_files kind=audio), instead of a clip. |
| `store` | boolean | default `true` | Clip: keep the beat grid on the clip (default true). |
| `limit` | integer | 1 to 2000, default `500` | Beats listed at most (all are stored). |

### `start_sequence_export` (Export a sequence of replays)

*changes things (refused when `readOnly` is on)*

Exports several replays (or ranges of one) one after the other with the same settings, each with its own edit (cameras, cuts, effects), then joins them into one MP4 with a transition between parts. With music, that file is the only sound (from musicStart in the file, musicOffset into the video, at musicVolume, faded out over the last musicFadeOut seconds); without, each part keeps its game sound, crossfaded on transitions. Opens each replay in turn (the replay open now when 'replay' is left out or 'current'). The part files are deleted unless keepParts. Runs on; get_sequence follows it, cancel_sequence stops it. Needs FFmpeg.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `parts` | array of object | required, 1 to 32 items | The parts in order: {replay (folder name, or 'current'), from, to (replay ticks; left out: the project's export range, else the whole replay), transition (into the next part: none, fade, fadeblack, fadewhite, wipeleft, wiperight, slideleft, slideright, circleopen, dissolve, zoomin), transitionSeconds (default 1)}. |
| `parts[].replay` | string |  | Folder name of the replay, or 'current'. |
| `parts[].from` | integer | 0 to 100000000 | First tick. |
| `parts[].to` | integer | 1 to 100000000 | Last tick. |
| `parts[].transition` | one of `none`, `fade`, `fadeblack`, `fadewhite`, `wipeleft`, `wiperight`, `slideleft`, `slideright`, `circleopen`, `dissolve`, `zoomin` | default `"none"` | Transition into the next part. |
| `parts[].transitionSeconds` | number | 0.05 to 10 | Length of the transition. |
| `name` | string |  | File name of the result (sequence by default); a taken name gets _2. |
| `music` | string |  | Music file of the audio folder (any format FFmpeg reads), the only sound of the result. |
| `musicOffset` | number | 0 to 36000 | Seconds into the video where the music starts. |
| `musicStart` | number | 0 to 36000 | Seconds into the music file where it starts. |
| `musicVolume` | number | 0 to 4 | Volume of the music, 0 to 4 (1 = as is). |
| `musicFadeOut` | number | 0 to 60 | Fade out at the end of the video, in seconds. |
| `keepParts` | boolean |  | Keep the part files beside the result (default false). |
| `gameAudio` | boolean |  | Without music: keep the game sound of the parts (default true). |
| `fps` | integer | 10 to 240 | Frames per second, 10 to 240 (the export settings when left out). |
| `quality` | integer | 0 to 51 | x264 quality factor (CRF), 0 to 51 (the export settings when left out). |
| `resolution` | one of `WINDOW`, `HD_720`, `FULL_HD_1080`, `QHD_1440`, `UHD_2160` |  | Size of every part (the export settings when left out). |
| `width` | integer | 16 to 7680 | Exact width, with height (even). |
| `height` | integer | 16 to 7680 | Exact height, with width (even). |

### `get_sequence` (Sequence progress)

*reads only*

How the sequence export goes: the part being exported of how many, its progress and the overall one, then the join, and how it ended (written with its file and length, failed with why, or cancelled).

No arguments.

### `cancel_sequence` (Cancel the sequence)

*changes things (refused when `readOnly` is on)*

Stops the running sequence export: the part being exported is cancelled and the part files are removed.

No arguments.

## Playing the game (player driving)

### `drive_status` (Drive status)

*reads only*

Whether AI driving is allowed and under way, the drive under way or the last one (steps, state, why it ended, fastest speed), and what the player sees: position, look, health, hotbar, the open screen and the entities in sight (ids for drive_look).

No arguments.

### `drive_move` (Move)

*changes things (refused when `readOnly` is on)*

Holds movement keys (relative to the look) for a while, with sprint, sneak or jump if asked, and can turn the look meanwhile. Normal walking and sprinting speed: these are the player's own keys. Needs 'AI driving' on in the settings. Returns the drive id at once, or with wait=true once it ended.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `direction` | one of `forward`, `back`, `left`, `right`, `forward_left`, `forward_right`, `back_left`, `back_right`, `none` | default `"forward"` | Movement keys to hold, relative to where the player looks. |
| `ticks` | integer | 1 to 1200, default `20` | How long to hold them, in ticks (20 per second). |
| `sprint` | boolean | default `false` | Hold the sprint key too (sprinting only happens forward, as by hand). |
| `sneak` | boolean | default `false` | Hold the sneak key too. |
| `jump` | boolean | default `false` | Hold the jump key too: the player jumps again each time it lands. |
| `yaw` | number | -3600 to 3600 | Turn to this yaw while moving (0 south, 90 west, 180 north, -90 east). |
| `pitch` | number | -90 to 90 | Turn to this pitch while moving (-90 up, 0 level, 90 down). |
| `rate` | number | 0.5 to 45 | Look speed in degrees per tick, default 15 (a quick mouse flick), 0.5 to 45. |
| `wait` | boolean | default `false` | Answer once the drive ended (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 60, default `30` | Longest wait with 'wait', in seconds. |

### `drive_look` (Look)

*changes things (refused when `readOnly` is on)*

Turns the look to a yaw and pitch, a point or an entity in sight, at a mouse-like speed; with 'ticks' it keeps it (or follows the entity) a while. Needs 'AI driving' on in the settings. Returns the drive id at once, or with wait=true once it ended.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `yaw` | number | -3600 to 3600 | Yaw to turn to (0 south, 90 west, 180 north, -90 east); kept when left out. |
| `pitch` | number | -90 to 90 | Pitch to turn to (-90 up, 0 level, 90 down); kept when left out. |
| `at` | array of number | 3 to 3 items | A point [x, y, z] to look at instead. |
| `entity` | string |  | Id of an entity in sight to look at instead (drive_status lists them); with 'ticks' the eyes follow it. |
| `ticks` | integer | 0 to 1200, default `0` | Keep the look (or follow the entity) this many ticks once there. |
| `rate` | number | 0.5 to 45 | Look speed in degrees per tick, default 15 (a quick mouse flick), 0.5 to 45. |
| `wait` | boolean | default `false` | Answer once the drive ended (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 60, default `30` | Longest wait with 'wait', in seconds. |

### `drive_jump` (Jump)

*changes things (refused when `readOnly` is on)*

Jumps once or a few times, on the spot. Needs 'AI driving' on in the settings. Returns the drive id at once, or with wait=true once it ended.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `times` | integer | 1 to 10, default `1` | How many jumps, one after the other on landing. |
| `wait` | boolean | default `false` | Answer once the drive ended (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 60, default `30` | Longest wait with 'wait', in seconds. |

### `drive_action` (Use or attack)

*changes things (refused when `readOnly` is on)*

Clicks or holds the use (right) or attack (left) mouse button on what the player looks at, through the game's own click handling: the usual reach, cooldowns and server checks apply. Needs 'AI driving' on in the settings. Returns the drive id at once, or with wait=true once it ended.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `use`, `attack` | required | Mouse button: use (right click: place, eat, open, use an item) or attack (left click: hit, break). |
| `clicks` | integer | 1 to 20, default `1` | How many clicks, a quarter of a second apart (when not held). |
| `hold` | integer | 1 to 1200 | Hold the button this many ticks instead of clicking (eat, draw a bow, break a block). |
| `wait` | boolean | default `false` | Answer once the drive ended (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 60, default `30` | Longest wait with 'wait', in seconds. |

### `drive_select` (Select a hotbar slot)

*changes things (refused when `readOnly` is on)*

Presses the number key of a hotbar slot. Needs 'AI driving' on in the settings. Returns the drive id at once, or with wait=true once it ended.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `slot` | integer | required, 1 to 9 | Hotbar slot 1 to 9, as the number keys. |
| `wait` | boolean | default `false` | Answer once the drive ended (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 60, default `30` | Longest wait with 'wait', in seconds. |

### `drive_inventory` (Open or close the inventory)

*changes things (refused when `readOnly` is on)*

Opens the inventory as its key does, or closes it (or a chest the player opened) as Esc does. Needs 'AI driving' on in the settings. Returns the drive id at once, or with wait=true once it ended.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `open` | boolean | required | True opens the inventory (the inventory key), false closes it (Esc). |
| `wait` | boolean | default `false` | Answer once the drive ended (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 60, default `30` | Longest wait with 'wait', in seconds. |

### `drive_follow_path` (Follow a path)

*changes things (refused when `readOnly` is on)*

Walks (or sprints) through points in order, turning towards each and jumping onto steps on the way. Stops at the last point; fails when stuck or out of time. No flying, no shortcut through walls. Needs 'AI driving' on in the settings. Returns the drive id at once, or with wait=true once it ended.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `points` | array of array of number | required, 0 to 32 items | Points [x, y, z] to walk through in order (feet position; x and z decide the arrival). |
| `sprint` | boolean | default `false` | Sprint on the straight parts. |
| `tolerance` | number | 0.3 to 3 | Distance in blocks that counts as arrived at the last point. |
| `timeoutSeconds` | integer | 1 to 300 | Give up after this many seconds (default from the length of the path). |
| `rate` | number | 0.5 to 45 | Look speed in degrees per tick, default 15 (a quick mouse flick), 0.5 to 45. |
| `wait` | boolean | default `false` | Answer once the drive ended (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 60, default `30` | Longest wait with 'wait', in seconds. |

### `drive_sequence` (Drive several steps)

*changes things (refused when `readOnly` is on)*

Runs up to 64 steps one after the other (move, look, jump, action, select, inventory, path, wait), as one drive: it stops at the first step that fails. Needs 'AI driving' on in the settings. Returns the drive id at once, or with wait=true once it ended.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `steps` | array of object | required, 1 to 64 items | The steps, in order. |
| `steps[].type` | one of `move`, `look`, `jump`, `action`, `select`, `inventory`, `path`, `wait` | required | Kind of step: move, look, jump, action, select, inventory, path, wait; the other fields are those of the matching drive_* tool (wait: 'ticks'). |
| `steps[].direction` | one of `forward`, `back`, `left`, `right`, `forward_left`, `forward_right`, `back_left`, `back_right`, `none` |  | move: movement keys, relative to the look. |
| `steps[].ticks` | integer | 0 to 1200 | move, wait: how long; look: how long to keep the look once there. |
| `steps[].sprint` | boolean |  | move, path: sprint. |
| `steps[].sneak` | boolean |  | move: sneak. |
| `steps[].jump` | boolean |  | move: hold jump. |
| `steps[].yaw` | number | -3600 to 3600 | move, look: yaw to turn to. |
| `steps[].pitch` | number | -90 to 90 | move, look: pitch to turn to. |
| `steps[].rate` | number | 0.5 to 45 | move, look, path: Look speed in degrees per tick, default 15 (a quick mouse flick), 0.5 to 45. |
| `steps[].at` | array of number | 3 to 3 items | look: a point to look at. |
| `steps[].entity` | string |  | look: id of an entity in sight. |
| `steps[].times` | integer | 1 to 10 | jump: how many jumps. |
| `steps[].action` | one of `use`, `attack` |  | action: use or attack. |
| `steps[].clicks` | integer | 1 to 20 | action: how many clicks. |
| `steps[].hold` | integer | 1 to 1200 | action: hold this many ticks instead. |
| `steps[].slot` | integer | 1 to 9 | select: hotbar slot 1 to 9. |
| `steps[].open` | boolean |  | inventory: open (true) or close (false). |
| `steps[].points` | array of array of number | 0 to 32 items | path: points [x, y, z] to walk through. |
| `steps[].tolerance` | number | 0.3 to 3 | path: arrival distance. |
| `steps[].timeoutSeconds` | integer | 1 to 300 | path: time limit. |
| `wait` | boolean | default `false` | Answer once the drive ended (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 60, default `30` | Longest wait with 'wait', in seconds. |

### `drive_stop` (Stop driving)

*reads only*

Stops the drive under way at once and lets go of every key. Always allowed, even when the server is read only: stopping only gives the controls back.

No arguments.

## Posing and animating

### `list_parts` (List model parts)

*reads only*

Names the parts of the model an actor or a recorded entity is drawn with (head, body, right_arm... for players and humanoids, tail, wings and the like for mobs and mod models whose parts have names), with their angles as drawn now and the pose keys of the target. The target must be in view: its parts are read from the frames being drawn. Players and humanoid mobs also get the skeleton: root (whole body), pelvis, lower_torso, waist (upper torso), neck, shoulders, forearms, hands, lower legs, feet, held items (right_item, left_item) and cape; 'parent' gives the part that carries each one. For a player model 'limits' gives, per bone, the range of rx, ry and rz set_pose_key accepts and what each direction does.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |

### `set_pose_key` (Key a part)

*changes things (refused when `readOnly` is on)*

Sets keys of a part of an actor or a recorded entity at a tick, one per channel given (rx, ry, rz rotations in degrees, tx, ty, tz offsets in model pixels, sx, sy, sz, su scales, tw twist in degrees), replacing the keys of those channels at that tick. Channels left out keep following the animation. Keys are joined by curves (Bezier with clamped auto handles by default). Saved and undoable like an edit in the editor. Player models: y points down and the face looks toward -z, so a negative rx swings an arm or a leg forward and up (-90 level, -180 straight up), a positive rz lifts the right arm out to the side (the left arm: negative), a forearm bends with a negative rx and a lower leg with a positive one; ry turns a limb around the body's vertical once it is raised, tw rolls it along its length. Rest is 0 everywhere. Angles past a joint's limits and keys that put a part inside another are refused with the reason and the nearest good value; the answer carries the check of the whole animation (check_animation). Example: right_arm rx -90 points ahead; right_forearm rx -90 bends the elbow square.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `part` | string | required | Part name (list_parts gives them). |
| `tick` | integer | 0 to 100000000 | Tick of the key; the play head when left out. |
| `layer` | string |  | Layer name or id; the base layer when left out. A new name makes an ADD layer. |
| `interpolation` | one of `CONSTANT`, `LINEAR`, `BEZIER` |  | Curve from this key to the next: CONSTANT, LINEAR or BEZIER (default for a new key). |
| `handles` | one of `AUTO`, `AUTO_CLAMPED`, `VECTOR`, `FREE`, `ALIGNED` |  | Bezier handles: AUTO_CLAMPED (default, no overshoot), AUTO, VECTOR, FREE or ALIGNED. |
| `limits` | one of `refuse`, `clamp`, `off` | default `"refuse"` | Player models: an angle a body cannot take (list_parts 'limits') is refused (default), set to the nearest allowed value (clamp) or kept (off, for a cartoon pose). |
| `collisions` | one of `refuse`, `warn` | default `"refuse"` | Player models: a key that puts a part inside another at its tick is refused (default) or kept and reported (warn). |
| `rx` | number | -3600 to 3600 | Rotation around X in degrees (an override layer sets the angle the part is drawn with, an add layer adds to it; several turns allowed). |
| `ry` | number | -3600 to 3600 | Rotation around Y in degrees (an override layer sets the angle the part is drawn with, an add layer adds to it; several turns allowed). |
| `rz` | number | -3600 to 3600 | Rotation around Z in degrees (an override layer sets the angle the part is drawn with, an add layer adds to it; several turns allowed). |
| `tx` | number | -512 to 512 | Offset of the pivot along X in model pixels (1/16 block, y points down in model space). |
| `ty` | number | -512 to 512 | Offset of the pivot along Y in model pixels (1/16 block, y points down in model space). |
| `tz` | number | -512 to 512 | Offset of the pivot along Z in model pixels (1/16 block, y points down in model space). |
| `sx` | number | 0.01 to 16 | Scale along the part's own X axis (1 = as modelled; an add layer multiplies). |
| `sy` | number | 0.01 to 16 | Scale along the part's own Y axis (1 = as modelled; an add layer multiplies). |
| `sz` | number | 0.01 to 16 | Scale along the part's own Z axis (1 = as modelled; an add layer multiplies). |
| `su` | number | 0.01 to 16 | Uniform scale (1 = as modelled), times the axis scales. |
| `tw` | number | -3600 to 3600 | Twist in degrees around the part's own length (its Y axis), after the rotation: forearm, leg, torso. |

### `edit_pose_keys` (Edit pose keys)

*changes things (refused when `readOnly` is on)*

Deletes or moves pose keys of a target: action=delete removes the keys at 'ticks' (of one part and channel when given, else of all), action=move moves the keys at 'tick' to 'newTick' (a key already there is replaced), action=interpolation sets the interpolation and handles of the keys at 'ticks'.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `delete`, `move`, `interpolation` | required | delete, move or interpolation. |
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `part` | string |  | Only this part. |
| `channel` | one of `rx`, `ry`, `rz`, `tx`, `ty`, `tz`, `sx`, `sy`, `sz`, `su`, `tw` |  | Only this channel. |
| `layer` | string |  | Only this layer (name or id). |
| `ticks` | array of integer | 1 to 512 items | delete, interpolation: ticks of the keys. |
| `tick` | integer | 0 to 100000000 | move: tick of the keys to move. |
| `newTick` | integer | 0 to 100000000 | move: where they go. |
| `interpolation` | one of `CONSTANT`, `LINEAR`, `BEZIER` |  | interpolation: CONSTANT, LINEAR or BEZIER. |
| `handles` | one of `AUTO`, `AUTO_CLAMPED`, `VECTOR`, `FREE`, `ALIGNED` |  | interpolation: handle type. |

### `set_pose_layer` (Pose layers)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a pose layer of a target. An OVERRIDE layer sets the angles of the channels it keys (blended by its weight), an ADD layer adds its values on top; muted layers do nothing, and when a layer is solo only solo layers play. Layers apply in order, the first one (base) first.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove` | required | add, update or remove. |
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `layer` | string | required | Name or id of the layer (the new name for add). |
| `name` | string |  | update: a new name. |
| `mode` | one of `OVERRIDE`, `ADD` |  | OVERRIDE or ADD. |
| `weight` | number | 0 to 1 | 0 to 1. |
| `mute` | boolean |  | Mutes the layer. |
| `solo` | boolean |  | Plays only the solo layers. |

### `set_part_rig` (Skeleton settings of a part)

*changes things (refused when `readOnly` is on)*

Sets how a part of a target moves: 'pivot' moves the point it turns around ([x, y, z] in model pixels from the model's own pivot, [0, 0, 0] puts it back), 'rotation' EULER blends the three angles one by one as keyed (several turns per key possible) while QUAT goes from key to key by the shortest rotation (no gimbal lock), 'inherit' false keeps the part's orientation when the parts carrying it turn (a head that keeps looking ahead while the torso turns), 'lock' and 'unlock' list channels the gizmo, pasted poses and set_pose_key leave alone. Saved and undoable.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `part` | string | required | Part name (list_parts gives them). |
| `pivot` | array of number | 3 to 3 items | Pivot offset [x, y, z] in model pixels. |
| `rotation` | one of `EULER`, `QUAT` |  | EULER or QUAT. |
| `inherit` | boolean |  | False keeps the part's orientation when its carriers turn. |
| `lock` | array of string | 0 to 11 items | Channels to lock (rx ... tw). |
| `unlock` | array of string | 0 to 11 items | Channels to unlock. |

### `mirror_pose` (Mirror a pose left/right)

*changes things (refused when `readOnly` is on)*

Keys at the tick the mirror image of the keyed pose of 'parts' (all parts with a left and a right side when left out): mode=swap trades both sides (the whole pose seen in a mirror), mode=copy copies each given part onto the other side (right_arm onto left_arm). Angles around Y and Z, the twist and the sideways offset change sign. Locked channels of the receiving part are left alone.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `parts` | array of string | 0 to 64 items | Parts to mirror (both sides of each pair for swap). |
| `mode` | one of `swap`, `copy` | default `"swap"` | swap (default) or copy. |
| `tick` | integer | 0 to 100000000 | Tick of the keys; the play head when left out. |
| `layer` | string |  | Layer name or id; the base layer when left out. |

### `solve_ik` (Point a limb (IK))

*changes things (refused when `readOnly` is on)*

Brings the end of a limb of a target to a world point and keys the rotations at the tick, in the base layer or 'layer'. On players and humanoid mobs the arm (leg) and its elbow (knee) joint are both keyed, 'bend' turning the elbow or knee around the limb; on other models the whole limb aims. The target must be in view at the play head, which should be the tick keyed (the limb is measured where it is drawn). Joints stay inside their limits: a point out of reach gets the nearest pose, reachable false and the blocks 'missing'. Keys hold for the whole track, unless 'hold' keeps the pose only from the tick for that many ticks, in a layer of its own faded in over 'blendIn' before it and out over 'blendOut' after. Answers the angles of each keyed part.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `part` | string | required | The limb, such as right_arm. |
| `x` | number | required, -30000000 to 30000000 | World X of the point. |
| `y` | number | required, -30000000 to 30000000 | World Y of the point. |
| `z` | number | required, -30000000 to 30000000 | World Z of the point. |
| `tick` | integer | 0 to 100000000 | Tick of the keys; the play head when left out. |
| `layer` | string |  | Layer name or id; the base layer when left out. |
| `bend` | number | -360 to 360 | Turn of the elbow or knee around the limb, degrees (0: elbows back, knees forward). |
| `hold` | integer | 0 to 100000000 | Ticks the pose holds after the tick; the keys then go to a layer of their own ('layer', or 'IK <part> @<tick>'). Left out: held for the whole track. |
| `blendIn` | integer | 0 to 200 | With hold: ticks the pose fades in before the tick (default 8). |
| `blendOut` | integer | 0 to 200 | With hold: ticks it fades out after the hold (default 8). |

### `list_animations` (List the library)

*reads only*

Lists the animations and poses saved in the library (shared by every replay), with the parts they key and the length of the animations in ticks, and the ready gestures and poses for player models that animate plays (wave, point, arms_crossed, sit...).

No arguments.

### `save_animation` (Save an animation)

*changes things (refused when `readOnly` is on)*

Saves the pose keys of a target from 'from' to 'to' (its first and last keys when left out) as a named animation of the library, every layer kept, starting at tick 0. Saving under a name already used replaces that animation.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `name` | string | required | Name of the animation. |
| `from` | integer | 0 to 100000000 | First tick. |
| `to` | integer | 0 to 100000000 | Last tick. |

### `apply_animation` (Apply an animation)

*changes things (refused when `readOnly` is on)*

Pastes an animation of the library on a target from 'tick' (the play head when left out): parts are matched by name (a player's arms are a quadruped's front legs), parts the target lacks are skipped, keys already at the pasted ticks are replaced.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `name` | string | required | Name of the animation (list_animations). |
| `tick` | integer | 0 to 100000000 | Where it starts; the play head when left out. |

### `save_emote` (Save pose keys as an emote)

*changes things (refused when `readOnly` is on)*

Saves the pose keys of a target (from 'from' to 'to', its first and last keys when left out; every layer, curve and handle kept) as an emote of the justreplay/emotes folder: it shows at once in list_emotes and plays with a CUSTOM_EMOTE action (param = the returned id) on any humanoid actor, in every replay. 'play' says what happens at the end: ONCE (back to the body's animation), LOOP or HOLD (keeps the last pose). An existing emote is never replaced unless 'overwrite' is true; Bedrock and Emotecraft files never are.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `name` | string | required | Name of the emote. |
| `play` | one of `ONCE`, `LOOP`, `HOLD` | default `"ONCE"` | End behaviour, ONCE by default. |
| `length` | integer | 1 to 100000000 | Length in ticks; the span of the keys when left out. |
| `loopStart` | integer | 0 to 100000000 | LOOP: tick it starts again from (0 by default). |
| `from` | integer | 0 to 100000000 | First tick. |
| `to` | integer | 0 to 100000000 | Last tick. |
| `overwrite` | boolean |  | Replace an emote of the same name. |

### `edit_emote` (Open an emote in pose mode)

*changes things (refused when `readOnly` is on)*

Pastes a pose-mode emote (save_emote) on a target from 'tick' (the play head when left out) as pose keys, layers and curves as saved, so it can be changed with set_pose_key and saved again with save_emote (overwrite=true).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `name` | string | required | Name or id of the emote. |
| `tick` | integer | 0 to 100000000 | Where it starts; the play head when left out. |

### `rename_emote` (Rename an emote)

*changes things (refused when `readOnly` is on)*

Renames a pose-mode emote (its file and its name). Refused when the new name is taken. The CUSTOM_EMOTE actions of the open replay that played it follow it to the new id (one undo step); other replays keep the old id.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string | required | Current name or id. |
| `to` | string | required | New name. |

### `delete_emote` (Delete an emote)

*deletes files (needs `allowDestructive`)*

Deletes a pose-mode emote file for good (Bedrock and Emotecraft files are never deleted).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string | required | Name or id of the emote. |

### `save_pose` (Save a pose)

*changes things (refused when `readOnly` is on)*

Saves the pose a target shows in the current frame (every part: rotations, and the offsets of the pose keys) as a named pose of the library. The target must be in view.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `name` | string | required | Name of the pose. |

### `apply_pose` (Apply a pose)

*changes things (refused when `readOnly` is on)*

Keys a pose of the library on a target at 'tick' (the play head when left out), in the base layer, parts matched by name.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `name` | string | required | Name of the pose (list_animations). |
| `tick` | integer | 0 to 100000000 | Tick of the keys; the play head when left out. |

## Anim

### `animate` (Animate actors)

*changes things (refused when `readOnly` is on)*

Plays ready gestures or library animations on one or more actors in one call. Each item plays in a layer of its own named after it, on top of the others: it fades in over 'blend' ticks (default 8, 0 cuts) and back out after its end, so bones it does not key keep moving (legs keep walking under a wave) and the bones it keys go back to what is below. Two items in a row on the same bones go straight from one pose to the next, never through the rest pose. Later items win over earlier ones on a bone they share. A layer with the same name is replaced. Each target's answer carries the check of its whole animation (check_animation). Example: {"items": [{"target": "Bob", "gesture": "wave", "tick": 0, "duration": 40}, {"target": "Bob", "gesture": "arms_crossed", "tick": 40, "duration": 60}]}.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `items` | array of object | required, 1 to 32 items | What to play. |
| `items[].target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `items[].gesture` | string |  | A ready gesture or pose (list_animations, 'gestures'). |
| `items[].animation` | string |  | Or an animation of the library (list_animations). |
| `items[].tick` | integer | 0 to 100000000 | Where it starts; the play head when left out. |
| `items[].duration` | integer | 1 to 72000 | Ticks a gesture lasts (a pose holds, a gesture repeats): default 40 for a pose, three cycles for a gesture. Library animations keep their length. |
| `items[].side` | one of `right`, `left` | default `"right"` | Which hand leads a gesture: right (default) or left. |
| `items[].blend` | integer | 0 to 200 | Fade in and out, in ticks (0 = cut). |
| `items[].layer` | string |  | Name of its layer (default: the gesture or animation name and its tick). |

### `check_animation` (Check an animation)

*reads only*

Checks the pose track of one or more humanoid targets tick by tick and lists what would look wrong: LIMIT (an angle a body cannot take, with the allowed range and the nearest allowed value), COLLISION (two body parts more than 1 px inside each other, with the bones and how deep), GROUND (the body under its feet line), JUMP (a rotation of more than 45 degrees in one tick) and SLIDE (a planted foot moving). Ticks in a row make one entry with from and to. Bones the track does not key are taken at rest.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `targets` | array of string | required, 0 to 16 items | Targets to check (Actor id or exact name, or the UUID of a recorded entity.). |
| `from` | integer | 0 to 100000000 | First tick; the start of each track when left out. |
| `to` | integer | 0 to 100000000 | Last tick; the end of each track when left out. |

### `preview_pose` (Preview poses)

*reads only*

Draws the pose of a humanoid target at up to 4 ticks from up to 5 angles in one picture, quickly, without rendering the world: one row per tick, one column per view. Boxes of a player model, right side orange, left side green, body blue, head skin coloured, a part inside another one red, the ground a grey line. The front view faces the actor (its right hand on the left of the picture).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `ticks` | array of integer | 1 to 4 items | Ticks to draw; the play head when left out. |
| `views` | array, each one of `front`, `three_quarter`, `side`, `back`, `top` |  | Views, in order (default front, three_quarter, side). |

## Model

### `model_info` (Read a Blockbench model)

*reads only*

Lists what the model of a model actor holds: its bones (name, parent, pivot in pixels, rest rotation in degrees), its animations (name, length in seconds, loop mode once/loop/hold, the bones each one moves) and its textures (frames of an animated texture, ticks per frame), and what the actor plays: its default animation, its animation actions and the bones it has keys on.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | A model actor: id or exact name. |

### `play_model_animation` (Play model animations)

*changes things (refused when `readOnly` is on)*

Plays animations of Blockbench models on the timeline, several items in one call. An item replaces what the model played before (crossfading over 'fade' ticks, 0 cuts) until its 'duration' ends (then what played before comes back, with the same fade) or the next item starts; with 'layer': true it plays on top instead, moving only the bones its animation keys, fading in and out. 'speed' scales its tempo, 'offset' skips ticks of its start, 'loop' overrides the file's loop mode. Each actor's answer carries the check of its motion (check_model_animation). Example: {"items": [{"target": "Robot", "animation": "walk", "tick": 0}, {"target": "Robot", "animation": "wave", "tick": 40, "duration": 30, "fade": 6}]}.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `items` | array of object | required, 1 to 64 items | What to play. |
| `items[].target` | string | required | A model actor: id or exact name. |
| `items[].animation` | string | required | Name of an animation of the model (model_info). |
| `items[].tick` | integer | 0 to 100000000 | Where it starts; the play head when left out. |
| `items[].duration` | integer | 0 to 72000 | Ticks it plays, 0 (default) until something else starts. |
| `items[].speed` | number | 0.05 to 20 | Tempo, 1 = as made (default). |
| `items[].offset` | integer | 0 to 72000 | Ticks of the animation skipped at its start (default 0). |
| `items[].loop` | one of `file`, `once`, `loop`, `hold` | default `"file"` | Loop mode: as the file says (default), once, loop or hold. |
| `items[].fade` | integer | 0 to 200 | Crossfade in ticks (default 5, 0 cuts). |
| `items[].layer` | boolean | default `false` | Plays on top of the base animation (default false). |

### `key_model_bones` (Key model bones)

*changes things (refused when `readOnly` is on)*

Keys bones of Blockbench model actors, several in one call: rotation rx, ry, rz in degrees, position tx, ty, tz in pixels, scale sx, sy, sz (1 = as made), as Blockbench's animator shows them, on top of the animation playing. Channels left out are not keyed. Keys go to the actor's pose track (base layer, or 'layer' by name, made when missing) with the same curves as other pose keys: edit_pose_keys and set_pose_layer work on them. Each actor's answer carries the check of its motion.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `items` | array of object | required, 1 to 64 items | Keys to set. |
| `items[].target` | string | required | A model actor: id or exact name. |
| `items[].bone` | string | required | Bone name (model_info). |
| `items[].tick` | integer | 0 to 100000000 | Tick of the key; the play head when left out. |
| `items[].rx` | number | -3600 to 3600 | Degrees. |
| `items[].ry` | number | -3600 to 3600 | Degrees. |
| `items[].rz` | number | -3600 to 3600 | Degrees. |
| `items[].tx` | number | -1024 to 1024 | Pixels. |
| `items[].ty` | number | -1024 to 1024 | Pixels. |
| `items[].tz` | number | -1024 to 1024 | Pixels. |
| `items[].sx` | number | 0 to 64 | Scale. |
| `items[].sy` | number | 0 to 64 | Scale. |
| `items[].sz` | number | 0 to 64 | Scale. |
| `items[].interp` | one of `bezier`, `linear`, `constant` | default `"bezier"` | Curve to the next key: bezier (default), linear or constant. |
| `items[].layer` | string |  | Layer name (default: the base layer). |

### `check_model_animation` (Check a model's motion)

*reads only*

Checks the motion of Blockbench model actors tick by tick: JUMP (a bone turning more than 45 degrees or moving more than 8 pixels in one tick, such as a cut between two animations) and GROUND (a cube more than 1 pixel under the ground the model stands on). Ticks in a row make one entry with from and to.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `targets` | array of string | required, 0 to 16 items | Model actors to check (A model actor: id or exact name.). |
| `from` | integer | 0 to 100000000 | First tick; the first animation action or key when left out. |
| `to` | integer | 0 to 100000000 | Last tick; the end of the last one when left out. |

## Lab

### `open_animation_lab` (Open the animation lab)

*changes things (refused when `readOnly` is on)*

Opens the animation lab: a neutral scene drawn by the mod itself (checker floor, one square per block and a darker line every five, a pole banded per block for heights, plain background, fixed light) with test actors and props, to try poses and animations before using them in a shot. It belongs to no replay: the replay and the project are not touched, and close_animation_lab goes back to them as they were. Opening again replaces the scene. Actors stand at x, y, z in blocks facing yaw (0 = toward +z), with a skin file of the skins folder or a copy of an actor of the open replay ('copy': its skin and its pose keys), and play gestures, library animations and poses from tick 0, plus keys of their own. Props: chair, bench, block, step, table (seat 0.5 block high; a sitting actor is lowered with y, by the lift the sit gesture gives). The answer has the four control views at the middle tick, the check and the times taken.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `actors` | array of object | 1 to 4 items | Test actors (one plain actor when left out). |
| `actors[].name` | string |  | Name used by the other lab tools (default A, B, C, D). |
| `actors[].skin` | string |  | A PNG of the skins folder (justreplay/skins); the plain mannequin when left out. |
| `actors[].slim` | boolean |  | Slim arms. |
| `actors[].copy` | string |  | Actor of the open replay (id or name) to copy: skin and pose keys. |
| `actors[].x` | number | -16 to 16 | Blocks. |
| `actors[].y` | number | -2 to 4 | Blocks. |
| `actors[].z` | number | -16 to 16 | Blocks. |
| `actors[].yaw` | number | -360 to 360 | Degrees, 0 faces +z. |
| `actors[].gesture` | string |  | Shortcut for one play item at tick 0. |
| `actors[].animation` | string |  | Shortcut for one play item at tick 0. |
| `actors[].pose` | string |  | Shortcut for one play item at tick 0. |
| `actors[].duration` | integer | 1 to 12000 | With the shortcut: ticks a gesture lasts. |
| `actors[].side` | one of `right`, `left` | default `"right"` | With the shortcut: which hand leads. |
| `actors[].play` | array of object | 1 to 16 items | What it plays, in order, later items over earlier ones. |
| `actors[].play[].gesture` | string |  | A ready gesture or pose (list_animations, 'gestures'). |
| `actors[].play[].animation` | string |  | Or an animation of the library. |
| `actors[].play[].pose` | string |  | Or a pose of the library (held from 'tick'), or a ready pose or gesture (played as 'gesture' is). |
| `actors[].play[].tick` | integer | 0 to 12000 | Where it starts (default 0). |
| `actors[].play[].duration` | integer | 1 to 12000 | Ticks a gesture lasts: default 40 for a pose, three cycles for a gesture. |
| `actors[].play[].side` | one of `right`, `left` | default `"right"` | Which hand leads a gesture. |
| `actors[].play[].blend` | integer | 0 to 200 | Fade in and out in ticks (default 8). |
| `actors[].keys` | array of object | 1 to 512 items | Pose keys of its own, on a top layer. |
| `actors[].keys[].part` | string | required | Bone (list_parts names them: head, right_arm, right_forearm, right_lower_leg...). |
| `actors[].keys[].tick` | integer | required, 0 to 12000 | Tick of the key. |
| `actors[].keys[].rx` | number | -720 to 720 | Degrees. |
| `actors[].keys[].ry` | number | -720 to 720 | Degrees. |
| `actors[].keys[].rz` | number | -720 to 720 | Degrees. |
| `actors[].keys[].tw` | number | -720 to 720 | Twist along the limb, degrees. |
| `actors[].keys[].tx` | number | -64 to 64 | Offset, model pixels. |
| `actors[].keys[].ty` | number | -64 to 64 | Offset, model pixels. |
| `actors[].keys[].tz` | number | -64 to 64 | Offset, model pixels. |
| `props` | array of object | 1 to 8 items | Props. |
| `props[].type` | one of `chair`, `bench`, `block`, `step`, `table` | required | What it is. |
| `props[].x` | number | -16 to 16 | Blocks. |
| `props[].y` | number | -2 to 4 | Blocks. |
| `props[].z` | number | -16 to 16 | Blocks. |
| `props[].yaw` | number | -360 to 360 | Degrees, 0 = seat and step face +z. |
| `show` | boolean | default `true` | Show the lab on the game screen (default true). |

### `lab_render` (Render the animation lab)

*reads only*

Draws the lab in one picture without the game's renderer, in milliseconds: one cell per tick and view, the views of a tick side by side. front, side (the actor's right) and top are orthographic so lengths and angles read true; three_quarter and free have perspective, free turning around the scene by 'free'. Ticks are whole ticks, or from/to/step for slow motion (step 0.25 = four frames a tick). Helpers: skeleton (bones as lines), axes (red x, green y, blue z of each bone), collisions (parts inside each other or in a prop, in red), feet (green on the ground or a prop, blue lifted, red sunk), hands (path of each hand over the animation). 'angles' adds the angles of every keyed bone at each tick.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `views` | array, each one of `front`, `side`, `top`, `three_quarter`, `free` |  | Views, in order (default front, side, top, three_quarter). |
| `ticks` | array of integer | 1 to 16 items | Ticks to draw (default the middle). |
| `from` | number | 0 to 12000 | First tick of a run of frames. |
| `to` | number | 0 to 12000 | Last tick of the run. |
| `step` | number | 0.05 to 100 | Ticks between frames of the run (default 1). |
| `overlays` | array, each one of `skeleton`, `axes`, `collisions`, `feet`, `hands` |  | Helpers (default collisions, feet). |
| `freeYaw` | number | -360 to 360 | free view: degrees around the scene from the first actor's front (default 210). |
| `freePitch` | number | -89 to 89 | free view: degrees down (default 25). |
| `freeDistance` | number | 1 to 64 | free view: distance in blocks (fitted when left out). |
| `cellWidth` | integer | 64 to 1280 | Pixels (default 320; cells shrink to fit 1280x720). |
| `cellHeight` | integer | 64 to 720 | Pixels (default 240). |
| `angles` | boolean |  | List the angles of the keyed bones at each tick. |

### `lab_check` (Check the animation lab)

*reads only*

Checks every lab actor tick by tick: LIMIT, COLLISION, GROUND, JUMP and SLIDE as check_animation, PROP (a body part more than 1 px inside a prop) and OVERLAP (two actors more than 3 px inside each other). Two actors touching less deep (a handshake, a hug) are listed under 'contacts', not as problems. The picture shows the first tick of the first 4 problems, one row each, front, side and three-quarter with the collisions and feet drawn.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `from` | integer | 0 to 12000 | First tick (default 0). |
| `to` | integer | 0 to 12000 | Last tick (default the end of the scene). |

### `lab_save` (Save from the animation lab)

*changes things (refused when `readOnly` is on)*

Saves what a lab actor plays to the library, for any project: kind=animation keeps its pose keys from 'from' to 'to' (every layer, starting at tick 0), kind=pose the pose it has at 'tick'. A name already in the library is kept unless 'overwrite' is true.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `actor` | string |  | Lab actor (default the first). |
| `name` | string | required | Name in the library. |
| `kind` | one of `animation`, `pose` | default `"animation"` | animation (default) or pose. |
| `from` | integer | 0 to 12000 | animation: first tick (default 0). |
| `to` | integer | 0 to 12000 | animation: last tick (default the end). |
| `tick` | integer | 0 to 12000 | pose: the tick (default 0). |
| `overwrite` | boolean |  | Replace an entry of the same name. |

### `close_animation_lab` (Close the animation lab)

*reads only*

Closes the lab and puts back the screen it was opened over (the replay editor, a menu...), the replay and the project exactly as they were. Saved library entries stay.

No arguments.

## Batch

### `batch` (Run several tools)

*changes things (refused when `readOnly` is on)*

Runs up to 50 tool calls in one request, in the order given, and returns one result per call (ok, the tool's JSON or its error). Each call gets the checks it would get on its own: a read only server refuses the calls that change something, deleting files needs the player's permission, arguments are checked the same way. stopOnError stops at the first failed call (the rest are reported as skipped). A batch cannot contain another batch. Pictures of render_frame calls come back in order before the JSON, up to 8 MB in all. The changes of a batch are one step of the undo history (oneUndoStep=false keeps a step per call). state=true adds 'state', the answer of scene_state after the calls. trial=true runs the calls, adds 'state', then puts the project back as it was: try a change, read its problems, then send it again without trial. Example: {"calls": [{"tool": "edit_actor", "arguments": {"action": "add", "name": "Alex", "x": 10.5, "z": 4.5}}, {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Alex", "tick": 40, "type": "WAVE"}}], "state": true}.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `calls` | array of object | required, 1 to 50 items | The calls, in order: {"tool": name, "arguments": {...}}. |
| `calls[].tool` | string | required | Name of the tool, as tools/list gives it. |
| `calls[].arguments` | object |  | Its arguments, as for a call of its own. |
| `stopOnError` | boolean | default `false` | Stop at the first call that fails. |
| `oneUndoStep` | boolean | default `true` | The changes of the batch make one step of the undo history. |
| `state` | boolean | default `false` | Adds the scene_state of the play head after the calls. |
| `trial` | boolean | default `false` | Puts the project back as it was after the calls (and adds the state): nothing stays. |

## Storyboard and scripted scenes

### `get_shots` (List the storyboard)

*reads only*

The shots of the open project in film order: range, takes (camera of each), selected take, transition into the next shot, problems, and the length of the film in seconds.

No arguments.

### `edit_shots` (Edit the storyboard)

*changes things (refused when `readOnly` is on)*

action=add (from, to, camera: id or name of a project camera, or 'cuts' for the cut track; name, replay, transition, transitionSeconds, index), update (shot plus name, from, to, transition, transitionSeconds, preset: a transition preset cut|fade|dissolve|flash|wipe_left|wipe_right|slide|zoom|iris|soft_wipe|whip, note), remove (shot), add_take (shot, camera, name), select_take (shot, take: id, name or number), remove_take (shot, take), reorder (order: shot ids or names, first to last). Shots play in list order, whatever their place in the replay.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove`, `add_take`, `select_take`, `remove_take`, `reorder` | required | What to do. |
| `shot` | string |  | Shot id or name. |
| `name` | string |  | Shot or take name. |
| `from` | integer | 0 to 100000000 | First tick. |
| `to` | integer | 1 to 100000000 | Last tick. |
| `camera` | string |  | Camera id or name, or 'cuts'. |
| `replay` | string |  | Replay id of another saved replay (the open one when left out). |
| `transition` | one of `none`, `fade`, `fadeblack`, `fadewhite`, `wipeleft`, `wiperight`, `slideleft`, `slideright`, `circleopen`, `dissolve`, `zoomin` |  | Transition into the next shot. |
| `transitionSeconds` | number | 0.05 to 10 | Transition length in seconds. |
| `preset` | one of `cut`, `fade`, `dissolve`, `flash`, `wipe_left`, `wipe_right`, `slide`, `zoom`, `iris`, `soft_wipe`, `whip` |  | Transition preset. |
| `take` | string |  | Take id, name or number (1 = first). |
| `note` | string |  | Free note. |
| `index` | integer | 0 to 32 | Place in the list (0 = first). |
| `order` | array of string | 0 to 32 items | Shot ids or names in film order. |

### `create_shots` (Build a scripted scene)

*changes things (refused when `readOnly` is on)*

Creates in one undoable step everything a short script needs. shots: [{name, from, to, transition (none, fade, fadeblack, fadewhite, wipeleft, wiperight, slideleft, slideright, circleopen, dissolve, zoomin), transitionSeconds, camera, takes: [camera...]}] where a camera is {preset: orbit|crane|travelling|dolly_zoom|establishing, subject: [x,y,z], start: [x,y,z] (camera feet, default 6 blocks south of the subject), degrees, radius, height, distance, fov} (an establishing move is pulled in front of the walls on its way and ends before them: its shot says pulledInFrontOfWall) or {keyframes: [{tick,x,y,z,yaw,pitch,fov}]} (y is the eye) or {static: {x,y,z,yaw,pitch,fov}}; every camera gets its own project camera. actors: [{name (player skin), skin (file), keyframes: [{tick,x,y,z,yaw}] (y left out: on the ground), actions: [{tick,type,duration,param}], crowd: {count, shape GRID|CIRCLE|LINE|RANDOM, spacing, seed, skins: [names or files]}}]. scene: [{preset: explosion|falling_blocks|shockwave|smoke, x,y,z, tick}] or [{type: PARTICLES|PARTICLE_TEXT|LIGHT|SPOT_LIGHT|ORBIT|SHOCKWAVE|COLLAPSE (lights included), x,y,z, start, end, particle, values: {param: number}}]. titles: [{template (title|lower_third|chapter or a saved one), text, subtitle, tick}]. sounds: [{file (audio folder), tick, volume}]. replace=true clears the storyboard and the Script sound track first. Then render_preview.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `shots` | array of object | 1 to 32 items | Shots in film order. |
| `actors` | array of object | 1 to 64 items | Actors to add. |
| `scene` | array of object | 1 to 64 items | Scene effects, presets and lights. |
| `titles` | array of object | 1 to 64 items | Title cards. |
| `sounds` | array of object | 1 to 64 items | Sound clips. |
| `replace` | boolean | default `false` | Clear the storyboard and the Script sound track first. |

### `export_film` (Export the film)

*changes things (refused when `readOnly` is on)*

Exports every shot on its selected take, in storyboard order, joined with their transitions into one MP4 (a sequence export: follow it with get_sequence, stop it with cancel_sequence). With aspects, one film per format: the first starts now, the others wait in the export queue (get_export_queue), each file named after its format (film_16x9, film_9x16).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string |  | File name (default: film). |
| `resolution` | one of `WINDOW`, `HD_720`, `FULL_HD_1080`, `QHD_1440`, `UHD_2160` |  | Size (the export settings when left out). |
| `aspect` | string |  | Picture format: WIDE (16:9), VERTICAL (9:16), SQUARE (1:1), PORTRAIT (4:5), CINEMA (21:9) or SCREEN, or the ratio itself ("9:16"). The export settings when left out. |
| `aspects` | array of string | 0 to 6 items | Several picture formats, one film each, e.g. ["16:9", "9:16"]. |
| `loudness` | number | -30 to -9 | Integrated loudness of the sound in LUFS, -30 to -9 (-14 for most video sites), for this export only; the project's target (set_audio_mix loudness, the Audio tab) when left out. |
| `fps` | integer | 10 to 240 | Frames per second. |
| `crf` | integer | 0 to 51 | Quality, 0 best to 51 worst. |

### `render_preview` (Render a quick preview of the film)

*changes things (refused when `readOnly` is on)*

Same film as export_film at a small size and frame rate (426x240 by default, 20 fps, low quality) so it renders fast; review it, change the shots, render again.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string |  | File name (default: preview). |
| `width` | integer | 64 to 1280 | Width in pixels, even. |
| `height` | integer | 36 to 720 | Height in pixels, even. |
| `fps` | integer | 10 to 30 | Frames per second. |

## Coverage

### `standard_shots` (Standard shots of two people)

*changes things (refused when `readOnly` is on)*

Places the usual cameras of a scene between two subjects (actors or recorded entities) from where they stand at 'tick': wide, two_shot, over_shoulder_a/b (over the other one's shoulder), single_a/b (shot and reverse shot), close_a/b. Every camera stays on one side of the line between them (the 180 degree rule) and keeps aimed at its subject when 'follow' is on; an over the shoulder camera stands back far enough for the one in front to cover at most a quarter of a 16:9 frame; a camera behind a wall or inside a block is pulled in front of it. layout 'sequence' cuts from..to into one shot per camera in the order given; 'takes' makes one shot with a take per camera to choose from. The answer gives the line, the side and each camera, and 'crossings' lists the cuts that jump across the line, with the storyboard shots just before and after included. One undoable step.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `subjects` | array of string | required, 0 to 2 items | The two subjects A and B: actor:<id>, an actor's id or name, a UUID or an entity ref. |
| `from` | integer | 0 to 100000000 | First tick of the scene (default: the play head). |
| `to` | integer | 1 to 100000000 | Last tick of the scene (default: 10 seconds later, at most the end). |
| `tick` | integer | 0 to 100000000 | Where the subjects are measured (default: the middle of the scene). |
| `shots` | array, each one of `wide`, `two_shot`, `over_shoulder_a`, `over_shoulder_b`, `single_a`, `single_b`, `close_a`, `close_b` |  | Cameras in film order (default wide, two_shot, over_shoulder_a, over_shoulder_b, close_a, close_b). |
| `layout` | one of `sequence`, `takes` | default `"sequence"` | sequence: one shot per camera one after the other; takes: one shot with a take per camera. |
| `side` | one of `auto`, `left`, `right` | default `"auto"` | Side of the line from A to B the cameras stand on; auto takes the side of the camera the video shows at 'tick'. |
| `follow` | boolean | default `true` | Cameras keep aimed at their subject while it moves. |
| `focus` | boolean | default `false` | Cameras on one subject keep it in focus (a depth of field that follows its eyes). |
| `handheld` | one of `off`, `steady`, `handheld`, `walking`, `running` | default `"off"` | Handheld feel of every camera: off, steady, handheld, walking or running. |

## Photo mode

### `get_photo` (Photo scene)

*reads only*

The photo scene of the open replay: subjects, camera (eye position, yaw, pitch, roll, focal length and the field of view it gives), format and picture size, background, light rig, effects, output, the subjects that can be chosen (actors and recorded entities nearby), the saved presets and how the last render went.

No arguments.

### `photo_setup` (Set up the photo)

*changes things (refused when `readOnly` is on)*

Changes the photo scene; fields left out keep their value. subjects replaces the list (actor:<id> or a UUID, as get_photo lists them); onlySubjects hides every other entity. Camera: position (eye) with yaw, pitch, roll and focal (mm), or frame=true to frame the subjects from the current angles; orbitYaw/orbitPitch turn around them, dolly moves closer (below 1) or away. Format LANDSCAPE|PORTRAIT|SQUARE|FOUR_FIVE|THUMBNAIL|UHD|CUSTOM (CUSTOM uses width and height), scale multiplies it. background TRANSPARENT keeps real alpha; SOLID and GRADIENT use color and color2; hideSet hides the blocks behind them; WORLD is a normal frame. Shows the scene in the game at once.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `subjects` | array of string | 0 to 32 items | Subjects of the picture. |
| `onlySubjects` | boolean |  | Hide every entity that is not a subject. |
| `position` | array of number | 3 to 3 items | Eye position of the camera. |
| `yaw` | number | -360 to 360 | Camera yaw in degrees (0 looks south). |
| `pitch` | number | -90 to 90 | Camera pitch in degrees (90 looks down). |
| `roll` | number | -180 to 180 | Camera roll in degrees. |
| `focal` | number | 8 to 600 | Focal length in mm (35 mm equivalent). |
| `frame` | boolean |  | Frame the subjects from the camera angles. |
| `orbitYaw` | number | -360 to 360 | Turn around the subjects, degrees. |
| `orbitPitch` | number | -180 to 180 | Raise or lower around the subjects, degrees. |
| `dolly` | number | 0.05 to 20 | Distance factor to the subjects. |
| `format` | one of `LANDSCAPE`, `PORTRAIT`, `SQUARE`, `FOUR_FIVE`, `THUMBNAIL`, `UHD`, `CUSTOM` |  | Picture format. |
| `width` | integer | 16 to 16384 | Width of a CUSTOM format. |
| `height` | integer | 16 to 16384 | Height of a CUSTOM format. |
| `scale` | number | 0.25 to 4 | Multiplies the format size. |
| `grid` | one of `NONE`, `THIRDS`, `CENTER`, `GOLDEN`, `THIRDS_CENTER` |  | Composition guide of the preview. |
| `background` | one of `TRANSPARENT`, `SOLID`, `GRADIENT`, `WORLD` |  | Background. |
| `color` | string |  | Solid colour or gradient start, #RRGGBB. |
| `color2` | string |  | Gradient end, #RRGGBB. |
| `gradientAngle` | number | -360 to 360 | Gradient direction, degrees (90 = top to bottom). |
| `hideSet` | boolean |  | Hide the blocks behind a transparent, solid or gradient background. |
| `lights` | one of `NONE`, `KEY`, `KEY_FILL`, `RIM`, `THREE_POINT` |  | Studio light rig. |
| `lightIntensity` | number | 0 to 4 | Strength of the rig. |
| `ambient` | number | 0 to 1 | Studio ambient light, 0 to 1: lifts the subjects' light whatever the time and the world light. |
| `lightModel` | one of `OLD`, `NEW` |  | Colour model of the studio light: NEW keeps the texture and its contrast, OLD is the look of photos made before 1.4.0. |
| `exposure` | number | -3 to 3 | Exposure of the picture in stops, -3 to 3. |
| `protectHighlights` | boolean |  | New light model: bright parts roll off below white instead of clipping. |
| `showClipping` | boolean |  | Stripes over clipped highlights in the preview (never in the picture). |
| `groundShadow` | boolean |  | Soft shadow under the subjects. |
| `shadowOpacity` | number | 0 to 1 | Darkness of the ground shadow. |
| `grade` | one of `NONE`, `CINEMATIC`, `VINTAGE`, `NOIR`, `WARM`, `COLD`, `TEAL_ORANGE`, `BLEACH_BYPASS`, `NIGHT_BLUE`, `DREAMY`, `HIGH_KEY` |  | Grading preset. |
| `depthOfField` | boolean |  | Blur what is away from the focus. |
| `focus` | number | 0 to 256 | Focus distance in blocks, 0 = on the subjects. |
| `blur` | number | 0 to 24 | Blur strength of the depth of field. |
| `output` | one of `PNG`, `SEQUENCE`, `WEBM`, `GIF` |  | What photo_render writes. |
| `tick` | integer | -1 to 100000000 | Replay tick of the picture (first tick of an animation), -1 = play head. |
| `seconds` | number | 0.10000000149011612 to 30 | Length of an animation. |
| `fps` | integer | 5 to 60 | Frames per second of an animation. |
| `boomerang` | boolean |  | Play the animation forward then back. |
| `gifWidth` | integer | 0 to 16384 | Width of a GIF, 0 = picture size. |

### `photo_render` (Render the photo)

*changes things (refused when `readOnly` is on)*

Renders the photo scene into the export folder's photo folder: a PNG, a folder of PNG frames, a WebM with alpha (VP9 yuva420p) or a looping GIF, as output says (or the output given here). Returns at once; get_photo tells when the file is written.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string |  | File name, without extension. |
| `output` | one of `PNG`, `SEQUENCE`, `WEBM`, `GIF` |  | Output for this render only. |

### `live_photo` (Live photo mode)

*changes things (refused when `readOnly` is on)*

Opens (open=true) or closes (open=false) the photo mode on the running game, with the player as the subject; then get_photo, photo_setup and photo_render work on it. Allowed only when the player switched on AI driving (drive.allowDriving), as for the drive tools. On a multiplayer world the camera stays near the player, never sees through blocks and the picture keeps its limits.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `open` | boolean | default `true` | True to open, false to close. |

### `list_photo_presets` (Photo presets)

*reads only*

Names of the saved photo presets.

No arguments.

### `save_photo_preset` (Save a photo preset)

*changes things (refused when `readOnly` is on)*

Saves the photo scene under a name, with the camera relative to the subjects. An existing preset of that name is only replaced with replace=true.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string | required | Preset name. |
| `replace` | boolean | default `false` | Replace a preset of that name. |

### `apply_photo_preset` (Apply a photo preset)

*changes things (refused when `readOnly` is on)*

Takes the look of a saved preset (format, background, light, effects, output) and, with framing=true, its camera placed the same way around the current subjects. Shows it at once.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string | required | Preset name. |
| `framing` | boolean | default `true` | Take the camera of the preset too. |

### `photo_lights` (Photo lights placed by hand)

*changes things (refused when `readOnly` is on)*

Lights of the photo that stay where you put them. list; editable turns the studio rig into such lights at the places it gives them now (or places one key light without a rig); add places one at 'position' looking at 'aimPoint' (the subjects by default); update changes one (light = id or name): position, aimPoint (it then always looks at that point), aim (FREE, POINT, TARGET), aimTarget, aimPart, name, color, intensity, cone (half angle), softness, range, shadow, enabled; remove deletes one; reset drops them all so the rig places itself again; copy_to_scene copies them into the film's scene effects from the play head (one undo step of the project). They never change the film otherwise, and are saved in photo presets.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `list`, `editable`, `add`, `update`, `remove`, `reset`, `copy_to_scene` | required | What to do. |
| `light` | string |  | update, remove: id or exact name of the light. |
| `position` | array of number | 3 to 3 items | add, update: where the light is [x, y, z]. |
| `aimPoint` | array of number | 3 to 3 items | add, update: the point it looks at [x, y, z]. |
| `aim` | one of `FREE`, `POINT`, `TARGET` |  | add, update: what it points at. FREE keeps its direction; POINT looks at aimPoint (or where it shines now); TARGET follows aimTarget at aimPart. |
| `aimTarget` | string |  | add, update: with aim TARGET, recorder, actor:<id> or an entity UUID (list_entities). |
| `aimPart` | one of `HEAD`, `CHEST`, `CENTER`, `FEET` |  | add, update: with aim TARGET, the body part it looks at. |
| `name` | string |  | add, update: its name. |
| `color` | string |  | add, update: colour, #RRGGBB. |
| `intensity` | number | 0 to 20 | add, update: strength. |
| `cone` | number | 1 to 180 | add, update: half angle of the cone in degrees (180 = point light). |
| `softness` | number | 0 to 1 | add, update: soft edge of the cone, 0 to 1. |
| `range` | number | 1 to 64 | add, update: reach in blocks. |
| `shadow` | number | 0 to 1 | add, update: short screen space shadow, 0 to 1. |
| `enabled` | boolean |  | add, update: false hides it. |

## Screens and render limits

### `get_screen` (Screens and render limits)

*reads only*

The player's screens as the game's window library sees them: size in real pixels (after the system's display scaling is undone), refresh rate, aspect ratio and orientation, and which one shows the game; the game window's size in real pixels, full screen or minimised; free disk space, Java memory, video memory when the driver tells it, and the largest picture side the graphics card renders. Anything the system does not tell is null with the reason. Changes nothing.

No arguments.

## Resources

- `justreplay://state`: Same as the get_state tool.
- `justreplay://replays`: The 500 newest saved replays, as list_replays gives them.
- `justreplay://project`: Summary of the project of the replay open in the game.
- `justreplay://markers`: The markers of the replay open in the game.
- `justreplay://markers/{id}`: One marker of the replay open in the game, by id.

## Server instructions

What the server tells every client when it connects:

> Just Replay records Minecraft sessions as replays and edits them into videos (cameras, actors, audio, effects, overlays, markers), inside the player's game. Start with get_state to see what the mod is doing and whether a replay is open; list_replays gives the saved replays and their ids; get_project shows the edit of a replay; list_markers and get_marker give its markers with their notes, which often say what the player wants. Times are ticks (20 per second), also given as text such as 1:02.5. To see the replay: render_frame draws the frame of a tick as a picture (from the project's camera, the current view or a camera you place), list_entities and get_entity tell what is in the world at a tick, get_entity_track follows one entity over time, get_world, get_block and list_players describe the world, and project_to_screen tells where points, markers or entities fall on a frame of the same camera and size. Positions are in blocks, angles in degrees (yaw 0 looks south, +Z). To drive it: open_replay and close_replay, set_playback, seek and set_camera play the replay; the edit_* and set_* tools change its edit (cameras, keyframes, cuts, speed, actors and their actions, audio, effects, overlays, world, entities, markers) exactly as the editor does: each change is saved at once and undo takes it back. start_recording, stop_recording and save_instant_replay record; start_export, get_export and cancel_export make videos, which never overwrite a file. Positions of cameras are the eye, as in render_frame. Deleting files is refused unless the player allows it in the settings. For many answers in one call: ground_height gives the ground over an area, check_camera_path finds where a camera path goes through blocks, plants, leaves or liquid, and render_frames draws several frames in one pass through the replay. Before exporting a film, check_film lists what a viewer would notice (same-skin doubles, things inside a head, the camera inside a block or an entity, a subject hidden by blocks, people passing through each other, feet in the ground or on air, things popping up or vanishing in view, missing terrain) with the shot and ticks of each; contact_sheet shows the start, middle and end of every shot on one picture. detect_beats finds the tempo of an audio clip and keeps its beats on the timeline; edit_cut and edit_camera_keyframe then take snap=beat or snap=bar. start_sequence_export chains several replays into one video with transitions and one music track; get_sequence follows it. To save round trips, batch runs up to 50 tool calls in one request, in order, with a result per call, as one undo step; trial=true shows the result and puts the project back. scene_state sums up the scene at a tick (actors, feet, camera, what it sees, problems). When the player switched on 'AI driving' (drive.allowDriving, off by default), the drive_* tools play the player's character in the live game, singleplayer or a server, with the keys and mouse a person uses: drive_move, drive_look, drive_jump, drive_action (use, attack), drive_select (hotbar), drive_inventory, drive_follow_path, or drive_sequence for several steps. Each returns a drive id at once (or waits with wait=true); drive_status tells how it goes, drive_stop stops it. Normal speed and reach only, and any key or mouse move of the player stops it. Start a recording first (start_recording) to film the scene. To pose and animate: list_parts names the model parts of an actor or a recorded entity; set_pose_key keys their rotations (rx, ry, rz in degrees) and offsets (tx, ty, tz in model pixels) at a tick, curves between keys; edit_pose_keys deletes or moves keys, set_pose_layer manages layers; solve_ik points a limb at a world point; save_animation, apply_animation, save_pose and apply_pose use the library. animate plays ready gestures (list_animations lists them) or library animations on several actors in one call, pose to pose; check_animation lists collisions, limits, jumps and sliding feet; preview_pose draws poses from several angles in one quick picture. For Blockbench model actors: model_info lists bones and animations, play_model_animation plays them on the timeline (crossfades, layers), key_model_bones keys bones yourself and check_model_animation finds jumps and cubes under the ground. open_animation_lab opens a test scene of its own (actors with any skin, chair, bench, step, table) to try gestures and animations away from the project, lab_render shows it from the front, side, top and three-quarter cameras in one picture, lab_check lists collisions, limits and sliding feet with their frame, lab_save keeps the result in the library, close_animation_lab goes back with the project unchanged. Storyboard: get_shots lists the shots (a replay range seen through a take, a camera of the project) in film order; edit_shots adds, updates, reorders shots and their takes; create_shots builds a whole written scene in one undoable call (shots with camera presets or keyframes, actors with actions or crowds, scene effects and presets, lights, title cards, sounds); standard_shots places the usual cameras of two people talking, on one side of the line between them; render_preview exports a small fast film of the shots to review, export_film the real one; follow either with get_sequence. Photo mode: get_photo shows the photo scene and the subjects to choose from; photo_setup sets subjects, camera (or frame=true to frame them), format, background (transparent, solid, gradient, world), studio light, effects and output; photo_render writes the picture or animation, follow it with get_photo; save_photo_preset and apply_photo_preset keep and reuse a look. live_photo opens the photo mode on the running game (no replay), only when the player allowed AI driving; its limits hold for every tool. get_screen gives the player's screens in real pixels, the one that shows the game, the game window and the free disk, memory and video memory: read it before choosing an export size.
