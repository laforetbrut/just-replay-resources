# Light, effects and world

8 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `edit_light`, `edit_scene_fx`, `edit_effect`, `set_effects`, `set_world`, `set_world_mood`, `edit_block_change`, `set_volume_keys`.

### `edit_light` (Edit a projected light)

*changes things (refused when `readOnly` is on)*

Lists, adds, changes or removes a projected light (a SPOT_LIGHT scene effect): a spotlight with a cone, or a point light with point=true. It lights blocks and entities through a post pass over the frame (at most 16 lights drawn, the brightest near the camera and in view); with a shader pack it lights entities only. A new light sits at the camera and shines where the view looks unless x, y, z or aimAt say otherwise. Every value can be animated with set_key and param (yaw, pitch, cone, softness, intensity, range, shadow, flicker, beam, offset_x, offset_y, offset_z). flicker (blinks a second, 0 = steady) makes the light blink the same way on every play and export; beam (0 to 1, 0 = none) fills the cone with haze so the light shows in the air.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `list`, `add`, `update`, `remove`, `set_key`, `remove_key` | required | list, add, update, remove, set_key or remove_key. |
| `fx` | string |  | Id or exact name of the light (all actions but list and add). |
| `name` | string |  | Name shown in the Particles and lights tab. |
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

### `edit_scene_fx` (Edit a scene effect)

*changes things (refused when `readOnly` is on)*

Lists, adds, changes or removes a scene effect, or sets and removes keyframes of its parameters. Kinds and their parameters (every kind also has offset_x, offset_y, offset_z): PARTICLES (rate, radius, height, velocity, spread, lifetime, size, max_screen); PARTICLE_TEXT (scale, yaw, reveal, dissolve, refresh, size, density, pitch, spin, wave, wave_length, wave_speed, scatter, spread); LIGHT (radius, level, falloff, flicker); SPOT_LIGHT (yaw, pitch, cone, softness, intensity, range, shadow, flicker, aim_x, aim_y, aim_z, beam); ORBIT (count, radius, height, speed, wobble, spin, scale, rise); SHOCKWAVE (radius, speed, height, width, ring, ground); COLLAPSE (radius, duration, lift, randomness, spin). An effect sits at a position (x, y, z) or follows an entity, from 'start' to 'end'; a new one lasts 5 seconds from the play head, 4 blocks in front of the view when no position is given. Everything is drawn on the client from the replay time and the seed: block copies float over the real blocks, the world never changes, particles spawn only while the replay plays or exports, except a sharp PARTICLE_TEXT (the default for new texts), placed on every frame, also paused. list answers the effects under 'effects' (and 'scene', the same list). PARTICLES: max_screen caps each particle at that percent of the frame height (0 to 100, 0 = no cap; quad particles only, which most are); a BEAM keeps its particles on the line (velocity 0) unless a velocity is given.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `list`, `add`, `update`, `remove`, `set_key`, `remove_key` | required | list, add, update, remove, set_key or remove_key. |
| `fx` | string |  | Id or exact name of the effect (all actions but list and add). |
| `type` | one of `PARTICLES`, `PARTICLE_TEXT`, `LIGHT`, `SPOT_LIGHT`, `ORBIT`, `SHOCKWAVE`, `COLLAPSE` |  | add: the kind of effect. |
| `name` | string |  | Name shown in the Particles and lights tab. |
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

### `set_world` (Set the world)

*changes things (refused when `readOnly` is on)*

Sets the time of day, moon, weather, fog, night vision and particles shown over the recording (RECORDED keeps what was recorded), or keyframes the time, rain or thunder (set_key, remove_key, clear_keys). A time keyframe fixes the time, as the Weather and time tab does.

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
