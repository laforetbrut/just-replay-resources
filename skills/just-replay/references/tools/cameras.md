# Cameras, cuts and framing

10 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `set_camera`, `edit_camera`, `edit_camera_keyframe`, `camera_preset`, `edit_cut`, `cut_on_beats`, `standard_shots`, `camera_view`, `get_framing`, `set_framing`.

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
| `followMode` | one of `BEHIND`, `SIDE`, `FRONT`, `ORBIT`, `MOUNTED`, `POINTS`, `EYES` |  | FOLLOW: BEHIND, SIDE, FRONT, ORBIT around the target, MOUNTED: fixed to the target, turning and leaning with it, POINTS: from point to point around it (edit_camera_keyframe), or EYES: what the target sees. |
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
| `frame` | one of `HEADING`, `ATTITUDE`, `COMPASS` |  | FOLLOW with POINTS: HEADING turns the points with the target and keeps the horizon level, ATTITUDE pitches and leans with it too, COMPASS keeps them on their side of the world (ahead is south). |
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

Edits the cut track, which says which camera is live from which tick. add makes a camera live from a tick (the play head when left out), with a blend of the camera move and a picture transition; update and remove act on the cut at 'tick'; end sets where the cut track ends (left out: with the replay) and removes the cuts from that tick on, which would never show (removedCuts). A video export covers the cut track when there is one.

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

Cuts between cameras on every few beats over a range, going round the list: the first beat goes to the first camera, the next cut to the second, and so on. The cuts already in the range are replaced, those before and after stay; a beat on the film's own end gets none. The beats are those of the music (detect_beats) or of the tempo set by hand; without any, a beat lasts 10 ticks.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `cameras` | array of string | required, 0 to 64 items | Ids or exact names of the cameras, in the order they come (at least two). |
| `from` | integer | 0 to 100000000 | First tick of the range (the play head when left out). |
| `to` | integer | 0 to 100000000 | Last tick of the range (the end of the replay when left out). |
| `every` | integer | 1 to 64 | Beats between cuts (4). |
| `blend` | integer | 0 to 200 | Ticks over which each camera move blends into the next, 0 for hard cuts. |
| `transitionPreset` | one of `cut`, `fade`, `dissolve`, `flash`, `wipe_left`, `wipe_right`, `slide`, `zoom`, `iris`, `soft_wipe`, `whip` |  | Picture transition given to every cut. |

### `standard_shots` (Standard shots of two people)

*changes things (refused when `readOnly` is on)*

Places the usual cameras of a scene between two subjects (actors or recorded entities) from where they stand at 'tick': wide, two_shot, over_shoulder_a/b (over the other one's shoulder), single_a/b (shot and reverse shot), close_a/b. Every camera stays on one side of the line between them (the 180 degree rule) and keeps aimed at its subject when 'follow' is on; an over the shoulder camera stands back far enough for the one in front to cover at most a quarter of a 16:9 frame; a camera behind a wall or inside a block is pulled in front of it. layout 'sequence' cuts from..to into one shot per camera in the order given; 'takes' makes one shot with a take per camera to choose from. The answer gives the line, the side and each camera, and 'crossings' lists the cuts that jump across the line, with the storyboard shots just before and after included. One undoable step.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `subjects` | array of string | required, 0 to 2 items | The two subjects A and B: actor:<id>, an actor's id or name, a UUID or an entity ref. |
| `from` | integer | 0 to 100000000 | First tick of the scene (default: the play head). |
| `to` | integer | 1 to 100000000 | Last tick of the scene (default: 10 seconds later, at most the end). |
| `tick` | integer | 0 to 100000000 | Where the subjects are measured (default: the middle of the scene). |
| `shots` | array, each one of `wide`, `two_shot`, `over_shoulder_a`, `over_shoulder_b`, `single_a`, `single_b`, `close_a`, `close_b` |  | Cameras in film order (default wide, two_shot, over_shoulder_a, over_shoulder_b, close_a, close_b). In a sequence, one given again gets another shot on the same camera; among takes it stays a single take (mergedShots). |
| `layout` | one of `sequence`, `takes` | default `"sequence"` | sequence: one shot per camera one after the other; takes: one shot with a take per camera. |
| `side` | one of `auto`, `left`, `right` | default `"auto"` | Side of the line from A to B the cameras stand on; auto takes the side of the camera the video shows at 'tick'. |
| `follow` | boolean | default `true` | Cameras keep aimed at their subject while it moves. |
| `focus` | boolean | default `false` | Cameras on one subject keep it in focus (a depth of field that follows its eyes). |
| `handheld` | one of `off`, `steady`, `handheld`, `walking`, `running` | default `"off"` | Handheld feel of every camera: off, steady, handheld, walking or running. |

### `camera_view` (Look through a camera, lock it to the view)

*changes things (refused when `readOnly` is on)*

The editor's camera view. enter: the editor shows what a camera sees (the camera is not changed); leave: back to the editor's view as it was; lock: moving the editor's view moves the camera (a still camera takes the view's place, a path camera gets a key at the play head; follow cameras refuse), shown by a banner, one undo step at unlock; unlock; state: read only. Needs the replay editor open.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `state`, `enter`, `leave`, `lock`, `unlock` | default `"state"` | What to do. |
| `camera` | string |  | enter or lock: id or name of the camera (the chosen one when left out). |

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
