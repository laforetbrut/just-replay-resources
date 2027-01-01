# Photos and thumbnails

8 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `get_photo`, `photo_setup`, `photo_render`, `list_photo_presets`, `save_photo_preset`, `apply_photo_preset`, `photo_lights`, `live_photo`.

### `get_photo` (Photo scene)

*reads only*

The photo scene of the open replay: whether the game shows it now (open), subjects, camera (eye position, yaw, pitch, roll, focal length and the field of view it gives), format and picture size, background, light rig, effects, output, the subjects that can be chosen (actors and recorded entities nearby), the saved presets and how the last render went.

No arguments.

### `photo_setup` (Set up the photo)

*changes things (refused when `readOnly` is on)*

Changes the photo scene; fields left out keep their value. subjects replaces the list (actor:<id> or a UUID, as get_photo lists them); onlySubjects hides every other entity. Camera: position (eye) with yaw, pitch, roll and focal (mm), or frame=true to frame the subjects from the current angles; orbitYaw/orbitPitch turn around them, dolly moves closer (below 1) or away. Format LANDSCAPE|PORTRAIT|SQUARE|FOUR_FIVE|THUMBNAIL|UHD|CUSTOM (CUSTOM uses width and height), scale multiplies it. background TRANSPARENT keeps real alpha; SOLID and GRADIENT use color and color2; hideSet hides the blocks behind them; WORLD is a normal frame. Shows the scene in the game at once, until open=false leaves it (the scene is kept). The film's frames and exports never show it.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `open` | boolean | default `true` | False, given alone, leaves the photo scene: the game shows the film again. |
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

### `live_photo` (Live photo mode)

*changes things (refused when `readOnly` is on)*

Opens (open=true) or closes (open=false) the photo mode on the running game, with the player as the subject; then get_photo, photo_setup and photo_render work on it. Allowed only when the player switched on AI driving (drive.allowDriving), as for the drive tools. On a multiplayer world the camera stays near the player, never sees through blocks and the picture keeps its limits.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `open` | boolean | default `true` | True to open, false to close. |
