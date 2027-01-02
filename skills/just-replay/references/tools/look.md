# Reading and looking

20 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `get_state`, `list_replays`, `get_project`, `list_markers`, `get_marker`, `find_highlights`, `list_files`, `get_screen`, `list_entities`, `get_entity`, `get_entity_track`, `list_players`, `get_world`, `get_block`, `ground_height`, `project_to_screen`, `render_frame`, `render_frames`, `scene_state`, `check_camera_path`.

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

### `find_highlights` (Find the highlights)

*changes things (refused when `readOnly` is on)*

Searches the recording of the open replay for its highlights (deaths, players killed, bosses, advancements, explosions, low health, big falls, fights) and puts the best ones on the timeline as markers, once: a recording already searched gives what was found then, and markers deleted since do not come back. Each highlight gives the tick it happens at, the ticks it runs over, its importance, who it is about and where.

No arguments.

### `list_files` (Files for the edit)

*reads only*

The files the edit can use, from the justreplay folders of the game: skins (PNG skins of player actors), models (Blockbench models of model actors, with their animations), audio (music and sounds for audio clips), images (picture overlays) and luts (LUT filters). Names are given as the edit stores them; the player adds files by dropping them in those folders.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `kind` | one of `skins`, `models`, `audio`, `images`, `luts` |  | Only this kind of file; all of them when left out. |
| `from` | integer | 0 to 2147483647, default `0` | Index of the first file of each kind (paging: the nextFrom of the last answer). |
| `limit` | integer | 1 to 500, default `100` | Files per kind at most. |

### `get_screen` (Screens and render limits)

*reads only*

The player's screens as the game's window library sees them: size in real pixels (after the system's display scaling is undone), refresh rate, aspect ratio and orientation, and which one shows the game; the game window's size in real pixels, full screen or minimised; free disk space, Java memory, video memory when the driver tells it, and the largest picture side the graphics card renders. Anything the system does not tell is null with the reason. Changes nothing.

No arguments.

### `list_entities` (Entities at a tick)

*reads only*

The entities of the replay world at a tick: id, ref, UUID, type, name, recorded entity or editor actor, position, rotation, velocity (blocks per second), health, equipment (vanilla slots, then the slots of Curios, Accessories and Trinkets as curios:<slot>, accessories:<slot>, trinkets:<group>/<slot>), vehicle and passengers. Filters: types, source, a name, a sphere around a point, a marker or an entity. Nearest first around a centre, by id otherwise; one page at a time: when entities are left out, more says how many and nextOffset gives the next page.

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
| `limit` | integer | 1 to 200, default `200` | Most entities given. |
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

### `list_players` (Players)

*reads only*

The players of the replay at a tick: who recorded it, the players present in the world with their position, and the tab list (name, game mode, latency).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |
| `limit` | integer | 1 to 200, default `100` | Most players of each list given. |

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

### `render_frame` (Render a frame)

*reads only*

Draws the frame of a tick of the open replay and returns it as a picture (JPEG by default, PNG for exact pixels) with the camera it was drawn from. By default it is a clean video frame, rendered the way the video export renders it (effects, letterbox, overlays, no editor), from the project's camera path when it has one, else from the current view; ui=true gives the window as the player sees it instead, editor and HUD included. A video frame is drawn at the size asked for, 16 to 4096 pixels a side and 3840x2160 pixels in all (1080x1920 for a phone thumbnail, 2560x1440): a bigger size is an error. A ui=true picture is at most 1280 pixels a side and 1280x720 in all, scaled down beyond. Takes about a second, longer while chunks load.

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
| `width` | integer | 1 to 100000 | Width in pixels (16 to 4096; ui=true: 64 to 1280). Left out, it follows the window's shape from the height, or is 640 when both are left out. |
| `height` | integer | 1 to 100000 | Height in pixels (16 to 4096; ui=true: 64 to 1280). Left out, it follows the window's shape. |
| `format` | one of `jpeg`, `png` | default `"jpeg"` | jpeg (small) or png (exact). |
| `quality` | integer | 1 to 100, default `80` | JPEG quality, 1 to 100. |
| `effects` | string |  | Whose camera effects (exposure, grade, depth of field...) a video frame wears, on top of the global ones: cut (the camera the film shows at that tick, the default, whatever camera draws the frame), none (global effects only), or the id or exact name of a camera of the project. The camera's BLUR and DEPTH_OF_FIELD come with it: only 'none' leaves them out. Not for ui=true. |
| `ui` | boolean | default `false` | true: the window as the player sees it, editor and HUD included, drawn at window size then scaled. false: a clean video frame like the export. |
| `warmup` | integer | 0 to 1200 | Frames drawn at least before the capture, then it waits for the chunks around the camera to be built (at most 1200 frames). 0 captures at once without waiting. Left out: 10 frames then the chunks; true is the same, false is 0. The result's warmup says how many frames it took and whether the world was ready. |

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
| `width` | integer | 1 to 100000 | Width in pixels, 16 to 4096 (at most 3840x2160 pixels in all). Left out, it follows the window's shape from the height, or is 640 when both are left out. |
| `height` | integer | 1 to 100000 | Height in pixels, 16 to 4096. |
| `format` | one of `jpeg`, `png` | default `"jpeg"` | jpeg (small) or png (exact). |
| `quality` | integer | 1 to 100, default `80` | JPEG quality, 1 to 100. |
| `effects` | string |  | Whose camera effects (exposure, grade, depth of field...) a video frame wears, on top of the global ones: cut (the camera the film shows at that tick, the default, whatever camera draws the frame), none (global effects only), or the id or exact name of a camera of the project. The camera's BLUR and DEPTH_OF_FIELD come with it: only 'none' leaves them out. Not for ui=true. |
| `warmup` | integer | 0 to 1200 | Frames drawn at least before each capture, then it waits for the chunks (as render_frame). 0 captures at once. |

### `scene_state` (State of the scene)

*reads only*

The scene at one tick in a single answer: the shot and the camera the video shows there, the recording player (place, height above the ground under it), every actor (place, facing, pose, the action it plays, its feet against the ground, whether the video's camera sees it), the people and mobs in view, the cameras of the project, and 'problems': what a viewer would notice at that tick (check_film's kinds that one look can see), each with what to change. Each actor also lists in 'keyIssues' its keyframes whose feet are off the ground or out of the frame, with the value that fixes it. Changes nothing. Examples: {} for the play head, {"tick": 1200}.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |

### `check_camera_path` (Check a camera path)

*reads only*

Where a camera path goes through blocks: samples the path every 'step' ticks and returns the stretches (spans) where the camera touches solid blocks, plants, leaves, liquid or other blocks, with their ticks, the first block touched, how many blocks and where the camera is, and the stretches (actorSpans) where it goes inside an actor, each actor where its keyframes and moves put it at that tick. camera is a camera id or name, or 'project' for the view the video shows (the storyboard's shots on their selected takes, each span naming its shot, else cuts and blends; a hard cut is a jump, not a passage). The world is the one of 'tick' (the play head by default): blocks that change later are not seen. The editor shows the same check on the path of the selected camera.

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
