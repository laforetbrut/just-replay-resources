# Titles, 2D layers and moving any object

7 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `edit_overlay`, `studio_objects`, `studio_edit`, `list_compositions`, `edit_composition`, `edit_comp_layer`, `edit_comp_effect`.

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

### `studio_objects` (List the studio objects)

*reads only*

Every object of the open project that has a place, a time or keys, as the editor's transform tool and timeline see it: id (type:key, stable across saves; path points and other objects without an id are keyed by their tick, so a change of time gives a new id), name, parent, position, rotation (yaw, pitch, roll in degrees, game convention), scale, what can be moved, turned or scaled (with the reason when not), time span, lock. Position is in world blocks, or an offset when 'attachedTo' is set. With 'timeline', the rows of the timeline by group with their blocks and key ticks. With 'tree', the collections of the scene tree and the order the world places are resolved in (parents first).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `types` | array, each one of `particles`, `particle_text`, `light`, `spot_light`, `orbit`, `shockwave`, `collapse`, `overlay`, `overlay_screen`, `camera`, `camera_key`, `camera_target`, `focus`, `cut`, `shot`, `actor`, `actor_key`, `actor_action`, `actor_visibility`, `equipment_change`, `skin_change`, `face_key`, `pose_animation`, `entity`, `marker`, `strike`, `block_override`, `world_keys`, `speed`, `image_fx`, `audio_clip`, `subtitle`, `comp_layer` |  | Only these types (ids such as particles, camera, camera_key). |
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
