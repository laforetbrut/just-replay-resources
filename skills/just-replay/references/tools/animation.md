# Posing, gestures and faces

23 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `animate`, `list_animations`, `apply_animation`, `save_animation`, `list_parts`, `set_pose_key`, `edit_pose_keys`, `set_pose_layer`, `set_part_rig`, `mirror_pose`, `solve_ik`, `save_pose`, `apply_pose`, `save_emote`, `edit_emote`, `rename_emote`, `delete_emote`, `check_animation`, `preview_pose`, `edit_face`, `list_expressions`, `save_expression`, `delete_expression`.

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

### `list_animations` (List the library)

*reads only*

Lists the animations and poses saved in the library (shared by every replay), with the parts they key and the length of the animations in ticks, and the ready gestures and poses for player models that animate plays (wave, point, arms_crossed, sit...).

No arguments.

### `apply_animation` (Apply an animation)

*changes things (refused when `readOnly` is on)*

Pastes an animation of the library on a target from 'tick' (the play head when left out): parts are matched by name (a player's arms are a quadruped's front legs), parts the target lacks are skipped, keys already at the pasted ticks are replaced.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `name` | string | required | Name of the animation (list_animations). |
| `tick` | integer | 0 to 100000000 | Where it starts; the play head when left out. |

### `save_animation` (Save an animation)

*changes things (refused when `readOnly` is on)*

Saves the pose keys of a target from 'from' to 'to' (its first and last keys when left out) as a named animation of the library, every layer kept, starting at tick 0. Saving under a name already used replaces that animation.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `target` | string | required | Actor id or exact name, or the UUID of a recorded entity. |
| `name` | string | required | Name of the animation. |
| `from` | integer | 0 to 100000000 | First tick. |
| `to` | integer | 0 to 100000000 | Last tick. |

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

### `edit_face` (Edit the 3D eyebrows of a character)

*changes things (refused when `readOnly` is on)*

3D eyebrows over the eyes of a player actor ('actor') or a recorded player ('entity'), off unless 'brows' is true (and the brows setting of the mod is on). update: 'brows', the placement in skin pixels (height from the chin to the brows' lower edge, gap between their inner ends, length, thickness, relief out of the face, angle in degrees, color '#RRGGBB' or 'skin'), the rest 'expression' and the automatic layers (speech: the brows follow the voice of the character's lines, subtitles whose speaker it is and recorded voice chat; idle: small moves of a living face; reactions: a jump on a hit or a loud sound nearby; each with an amount from 0 to 2). auto_place puts the brows over the eyes found on the skin; reset_placement goes back to that placement with the default style; copy_from takes the placement of 'from' (an actor or an entity). The Face track: add_key, update_key, remove_key at 'tick' with an 'expression', a second one 'mix' at 'mixAmount', an 'intensity' (0 to 2) and a transition of 'blend' ticks along 'curve'. clear removes the brows of the character. list_expressions gives the expression names.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `update`, `auto_place`, `reset_placement`, `copy_from`, `add_key`, `update_key`, `remove_key`, `clear` | required | What to do. |
| `actor` | string |  | Id or exact name of a player actor. |
| `entity` | string |  | A recorded player: an id from list_entities, a UUID or a name of the tab list. |
| `from` | string |  | copy_from: the actor (id or name) or recorded player (UUID or name) to copy from. |
| `brows` | boolean |  | update: show the brows. |
| `height` | number | 1 to 7.5 | Pixels from the chin up to the brows' lower edge. |
| `gap` | number | 0 to 6 | Pixels between the inner ends of the brows. |
| `length` | number | 0.800000011920929 to 4 | Length of a brow in pixels. |
| `thickness` | number | 0.30000001192092896 to 2 | Thickness of a brow in pixels. |
| `relief` | number | 0.20000000298023224 to 2 | How far the brows stand out of the face, in pixels (past 0.5 they show over the hat layer). |
| `angle` | number | -30 to 30 | Degrees at rest; positive lifts the inner ends. |
| `color` | string |  | '#RRGGBB', or 'skin' for the color read on the skin over the eyes. |
| `expression` | string |  | update: the expression before the first key. Keys: the expression of the key. |
| `speech` | boolean |  | Brows follow the voice. |
| `speechAmount` | number | 0 to 2 | Strength of the speech moves. |
| `idle` | boolean |  | Small moves at rest. |
| `idleAmount` | number | 0 to 2 | Strength of the idle moves. |
| `reactions` | boolean |  | Brows jump on a hit or a loud sound nearby. |
| `reactionAmount` | number | 0 to 2 | Strength of the reactions. |
| `tick` | integer | 0 to 100000000 | Keys: tick of the key (add_key: the play head when left out). |
| `newTick` | integer | 0 to 100000000 | update_key: moves the key to this tick. |
| `mix` | string |  | Keys: a second expression mixed in, or an empty string for none. |
| `mixAmount` | number | 0 to 1 | Keys: share of 'mix', 0 to 1 (0.4 = 60 % expression, 40 % mix). |
| `intensity` | number | 0 to 2 | Keys: 0 neutral, 1 the expression, up to 2 exaggerated. |
| `blend` | integer | 0 to 100 | Keys: ticks of the transition into the key (0 switches at once). |
| `curve` | one of `LINEAR`, `EASE_IN`, `EASE_OUT`, `EASE_IN_OUT` |  | Keys: shape of the transition. |

### `list_expressions` (Eyebrow expressions)

*reads only*

The expressions the brows can take: the built-in ones, those of the open film and the player's own, each with the raise (pixels), tilt (degrees, positive lifts the inner end) and arch (pixels) of the left and right brow (the character's sides).

No arguments.

### `save_expression` (Save an expression)

*changes things (refused when `readOnly` is on)*

Saves one of the player's own expressions to the expressions folder (a JSON file each, to share by copying it), replacing the one of that name. A saved expression can be keyed like the built-in ones; built-in names cannot be used. 'left' and 'right' are {raise, tilt, arch}; 'base' starts from another expression, else from the saved one of that name or neutral.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string | required | Name of the expression (at most 32 characters). |
| `base` | string |  | An expression whose shapes are taken first. |
| `left` | object |  | {raise, tilt, arch} of the character's left brow. |
| `right` | object |  | {raise, tilt, arch} of the right brow. |

### `delete_expression` (Delete an expression)

*deletes files (needs `allowDestructive`)*

Deletes the file of one of the player's own expressions. Films that use it keep their copy.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string | required | Name of the expression. |
