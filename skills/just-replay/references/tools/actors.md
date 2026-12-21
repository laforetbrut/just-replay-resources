# Actors, entities and emotes

12 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `edit_actor`, `edit_actor_keyframe`, `edit_actor_action`, `walk_actor`, `seat_actor`, `give_action_to_group`, `edit_entity`, `list_emotes`, `model_info`, `play_model_animation`, `key_model_bones`, `check_model_animation`.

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
| `tilt` | number | -3600 to 3600 | Model actors: the whole model leaning forward in degrees, any angle (180 = upside down, 360 = a full turn from 0), around its middle; not wrapped, so 0 then 360 makes a full turn. |
| `roll` | number | -3600 to 3600 | Model actors: the whole model leaning to its right in degrees, any angle, like tilt. |
| `animation` | string |  | Model actors: animation of the model it switches to at this keyframe (model_info), crossfaded over 5 ticks; an empty string removes the switch. |
| `snap` | one of `on`, `off`, `actor` |  | Ground snapping from this keyframe to the next: on, off, or actor (follow the actor's groundSnap, the default). While snapping, a height more than 1 block over the ground or 0.5 under its surface is kept, unless both keyframes of the stretch stand on the ground. |

### `edit_actor_action` (Edit an actor action)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a timed action of an actor: one shot animations (SWING_MAIN, HURT, JUMP...) and states held for 'duration' ticks or until the next IDLE (WALK, SIT, SLEEP, WAVE, LOOK_AT, WALK_TO, FOLLOW, EMOTE, DANCE...). An action is found by its tick and type. Parameters: LOOK_AT camera, an actor, speaker (whoever has spoken last, see talkMotion) or 'x y z', then '|head' to turn the head smoothly within the neck's limits or '|body' to let the body follow past 45 degrees; WANDER a radius; WALK_TO and RUN_TO 'x y z' (or 'target'); FOLLOW 'recorder|2.5'; ANIMATION a model animation, '|once' to play it once; ENTITY_EVENT an event byte; EMOTE an Emotecraft emote; DANCE 'style|bpm|origin tick'; CUSTOM_EMOTE 'file:animation'.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove` | required | add, update or remove. |
| `actor` | string | required | Id or exact name of the actor. |
| `tick` | integer | 0 to 100000000 | Tick of the action; add: the play head when left out. |
| `type` | one of `IDLE`, `WALK`, `RUN`, `SWING_MAIN`, `SWING_OFF`, `ATTACK`, `HURT`, `JUMP`, `DEATH`, `CROUCH`, `SIT`, `SLEEP`, `SWIM`, `ELYTRA`, `SPIN_ATTACK`, `USE_ITEM`, `BLOCK`, `BOW`, `EAT`, `AGGRESSIVE`, `WAVE`, `POINT`, `CHEER`, `HANDS_UP`, `LOOK_AT`, `LOOK_AROUND`, `WANDER`, `WALK_TO`, `RUN_TO`, `FOLLOW`, `FLY`, `ANIMATION`, `ENTITY_EVENT`, `EMOTE`, `DANCE`, `CUSTOM_EMOTE`, `EXPRESSION` |  | Type of the action: IDLE, WALK, RUN, SWING_MAIN, SWING_OFF, ATTACK, HURT, JUMP, DEATH, CROUCH, SIT, SLEEP, SWIM, ELYTRA, SPIN_ATTACK, USE_ITEM, BLOCK, BOW, EAT, AGGRESSIVE, WAVE, POINT, CHEER, HANDS_UP, LOOK_AT, LOOK_AROUND, WANDER, WALK_TO, RUN_TO, FOLLOW, FLY, ANIMATION, ENTITY_EVENT, EMOTE, DANCE, CUSTOM_EMOTE, EXPRESSION. |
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
| `type` | one of `IDLE`, `WALK`, `RUN`, `SWING_MAIN`, `SWING_OFF`, `ATTACK`, `HURT`, `JUMP`, `DEATH`, `CROUCH`, `SIT`, `SLEEP`, `SWIM`, `ELYTRA`, `SPIN_ATTACK`, `USE_ITEM`, `BLOCK`, `BOW`, `EAT`, `AGGRESSIVE`, `WAVE`, `POINT`, `CHEER`, `HANDS_UP`, `LOOK_AT`, `LOOK_AROUND`, `WANDER`, `WALK_TO`, `RUN_TO`, `FOLLOW`, `FLY`, `ANIMATION`, `ENTITY_EVENT`, `EMOTE`, `DANCE`, `CUSTOM_EMOTE`, `EXPRESSION` |  | Type of the action, when several share the tick. |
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
