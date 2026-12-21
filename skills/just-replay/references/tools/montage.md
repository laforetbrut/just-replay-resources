# Timeline, speed, shots and review

9 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `create_shots`, `get_shots`, `edit_shots`, `edit_speed`, `timeline_tracks`, `timeline_edit`, `check_film`, `contact_sheet`, `render_preview`.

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

### `edit_speed` (Edit the speed track)

*changes things (refused when `readOnly` is on)*

Edits the speed changes of previews and exported videos: speed keys (from a tick the replay runs at a speed, ramping smoothly to the next key with ramp=true), timelapses (a stretch played in some seconds of video), freezes (the picture stops for some seconds) and the speeds at which game sounds are heard. ramp lays a ramp with a key on every few beats of a range, from one speed to another; slowmo_on_beat slows the replay down just before every few beats and snaps back to normal speed on the beat. set_tail goes on 'tailSeconds' past the end of the recording: the recorded world holds its last tick while actors, cameras and effects carry on (0 removes it). clear removes them all but the tail.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `set_key`, `remove_key`, `add_timelapse`, `remove_timelapse`, `add_freeze`, `remove_freeze`, `set_sounds`, `ramp`, `slowmo_on_beat`, `set_tail`, `clear` | required | set_key, remove_key, add_timelapse, remove_timelapse, add_freeze, remove_freeze, set_sounds, ramp, slowmo_on_beat, set_tail or clear. |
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
| `tailSeconds` | number | 0 to 600 | set_tail: seconds the film goes on after the recording, 0 for none. |
| `orbit` | number | -720 to 720 | add_freeze: bullet time, degrees the camera turns around its target (or the point 4 blocks ahead) while the picture holds; 360 comes back to the start. 0 when left out. |
| `push` | number | -50 to 50 | add_freeze: bullet time, blocks the camera moves toward that point while the picture holds (negative: away). 0 when left out. |
| `soundMin` | number | 0.10000000149011612 to 8 | set_sounds: slowest speed at which game sounds play. |
| `soundMax` | number | 0.10000000149011612 to 8 | set_sounds: fastest speed at which game sounds play. |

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

### `render_preview` (Render a quick preview of the film)

*changes things (refused when `readOnly` is on)*

Same film as export_film at a small size and frame rate (426x240 by default, 20 fps, low quality) so it renders fast; review it, change the shots, render again.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string |  | File name (default: preview). |
| `width` | integer | 64 to 1280 | Width in pixels, even. |
| `height` | integer | 36 to 720 | Height in pixels, even. |
| `fps` | integer | 10 to 30 | Frames per second. |
