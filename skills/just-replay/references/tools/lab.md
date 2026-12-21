# Animation lab

5 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `open_animation_lab`, `lab_render`, `lab_check`, `lab_save`, `close_animation_lab`.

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
