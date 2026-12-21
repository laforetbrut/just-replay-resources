# Playing the character

10 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `drive_status`, `drive_move`, `drive_look`, `drive_jump`, `drive_action`, `drive_select`, `drive_inventory`, `drive_follow_path`, `drive_sequence`, `drive_stop`.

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
