# Replays, project and playback

18 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `open_replay`, `close_replay`, `set_playback`, `seek`, `undo`, `redo`, `save_project`, `replace_project`, `batch`, `set_editor_view`, `set_workspace`, `start_recording`, `stop_recording`, `save_instant_replay`, `rename_replay`, `delete_replay`, `import_replay`, `edit_marker`.

### `open_replay` (Open a replay)

*changes things (refused when `readOnly` is on)*

Opens a saved replay for watching and editing, as the replay list does, and waits until its world is shown (a few seconds, longer for a long replay). A replay already open is closed first, its edit saved. Refused while the player is in a world of their own (they leave it first), during a recording or an export. When the replay was recorded with other mods, the game asks the player first and the answer says so; force: true opens it without asking and lists the differences in modsChanged.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `replay` | string | required | Id of the saved replay (the 'id' field of list_replays). |
| `wait` | boolean | default `true` | Wait until the replay is shown; false answers as soon as it starts loading. |
| `force` | boolean | default `false` | Open a replay recorded with other mods without asking the player (the differences come back in modsChanged). A mods warning already on screen is dismissed. |

### `close_replay` (Close the replay)

*changes things (refused when `readOnly` is on)*

Closes the open replay and goes back to the title screen, as leaving it from the pause menu does; its edit is saved first. Refused while a video export runs (cancel_export stops it) and while the replay's resource packs are still loading, just after it opened.

No arguments.

### `set_playback` (Play, pause, speed)

*changes things (refused when `readOnly` is on)*

Plays or pauses the open replay and sets its speed (one of the steps of the speed keys: 0.1, 0.25, 0.5, 1, 2, 4 or 8). 'until' plays from the play head and pauses on that tick, the world moving on the way. The speed changes of the edit (edit_speed) apply on top while playing.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `playing` | boolean |  | true plays, false pauses. |
| `speed` | number | 0.1 to 8 | Playback speed, 1 is real time. |
| `until` | integer | 0 to 100000000 | Plays from the play head and pauses on this tick. |

### `seek` (Move the play head)

*changes things (refused when `readOnly` is on)*

Moves the play head of the open replay to a tick, a time, a marker (its start) or by some ticks, as the timeline does; it stays paused or playing. Give exactly one of tick, time, marker and by. tick 0 goes back to the start without reopening the replay.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to go to (20 per second). |
| `time` | string |  | Time to go to, such as 1:02.5, 62.5 (seconds) or 1:00:02. |
| `marker` | string |  | Id of a marker (list_markers gives them), or its exact name when no other marker has it. |
| `by` | integer | -100000000 to 100000000 | Ticks to move from the play head, negative to go back. |

### `undo` (Undo)

*changes things (refused when `readOnly` is on)*

Takes back the last changes of the edit, as Ctrl+Z in the editor does. The history is the editor's, shared with the player: it holds the last 100 changes made since the replay opened, by hand or over MCP, and is lost when the replay closes.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `steps` | integer | 1 to 50, default `1` | How many changes to take back. |

### `redo` (Redo)

*changes things (refused when `readOnly` is on)*

Applies again the changes undo took back, as Ctrl+Y in the editor does; a new change empties it.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `steps` | integer | 1 to 50, default `1` | How many changes to apply again. |

### `save_project` (Save the edit)

*changes things (refused when `readOnly` is on)*

Writes the edit of the open replay to its project.json. Every change made in the editor or over MCP is already saved when it is made, as the editor does; this writes it once more and says what the edit holds.

No arguments.

### `replace_project` (Replace the whole edit)

*changes things (refused when `readOnly` is on)*

Puts a complete project in place of the edit of the open replay, in one change: undo brings the old edit back in one step. The project is the project.json form (get_project detail=raw gives the current one): a section left out becomes empty or its default, nothing of the old edit is kept. All of it is checked first and nothing changes when anything is wrong: unknown fields, unreadable values, camera ids given twice, cuts naming a camera that is not there, ticks outside the replay, entries the project would drop. The answer counts each section before and after. dryRun checks and counts without replacing.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `project` | object | required | The whole project, as project.json stores it. |
| `dryRun` | boolean | default `false` | Only check the project and give the counts; the edit stays as it is. |

### `batch` (Run several tools)

*changes things (refused when `readOnly` is on)*

Runs up to 50 tool calls in one request, in the order given, and returns one result per call (ok, the tool's JSON or its error). Each call gets the checks it would get on its own: a read only server refuses the calls that change something, deleting files needs the player's permission, arguments are checked the same way. stopOnError stops at the first failed call (the rest are reported as skipped). A batch cannot contain another batch. Pictures of render_frame calls come back in order before the JSON, up to 8 MB in all. The changes of a batch are one step of the undo history (oneUndoStep=false keeps a step per call). state=true adds 'state', the answer of scene_state after the calls. trial=true runs the calls, adds 'state', then puts the project back as it was: try a change, read its problems, then send it again without trial. Example: {"calls": [{"tool": "edit_actor", "arguments": {"action": "add", "name": "Alex", "x": 10.5, "z": 4.5}}, {"tool": "edit_actor_action", "arguments": {"action": "add", "actor": "Alex", "tick": 40, "type": "WAVE"}}], "state": true}.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `calls` | array of object | required, 1 to 50 items | The calls, in order: {"tool": name, "arguments": {...}}. |
| `calls[].tool` | string | required | Name of the tool, as tools/list gives it. |
| `calls[].arguments` | object |  | Its arguments, as for a call of its own. |
| `stopOnError` | boolean | default `false` | Stop at the first call that fails. |
| `oneUndoStep` | boolean | default `true` | The changes of the batch make one step of the undo history. |
| `state` | boolean | default `false` | Adds the scene_state of the play head after the calls. |
| `trial` | boolean | default `false` | Puts the project back as it was after the calls (and adds the state): nothing stays. |

### `set_editor_view` (Editor view)

*changes things (refused when `readOnly` is on)*

Switches what the editor draws over the replay and what the replay shows: showPath (camera paths and gizmos, with their collision warnings), showMarkers (markers in the world) and projectHidesRecorder (the recording player is not drawn; projects of 1.4.3 to 1.4.7 start with it on), saved in the project and undoable, as is hideFloatingTexts (holograms: text displays and the names of invisible or marker armor stands of the recording); hideRecorder hides the recording player for this session only, without changing the project (scene jobs hide it by default). Only the recorder and floating text switches show in video frames.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `showPath` | boolean |  | Draw the camera paths in the editor. |
| `showMarkers` | boolean |  | Draw the markers in the world. |
| `projectHidesRecorder` | boolean |  | Hide the recording player in the project (frames and exports included). |
| `hideFloatingTexts` | boolean |  | Hide the floating texts of the recording in the project (frames and exports included). |
| `hideRecorder` | boolean |  | Hide the recording player for this session (frames and exports included). |

### `set_workspace` (Editor workspace)

*changes things (refused when `readOnly` is on)*

Shows a workspace of the replay editor, as the bar at its top does: ALL (every tab), SCENE (cameras, actors, entities, world, scene tree, scene effects, markers), ANIMATION (opens pose mode on the selected actor or entity), EDIT (compositions, shots, texts, sound, effects, export) or IMAGE (opens photo mode). The selection and the play head stay. mode sets the simple or advanced mode of that workspace, each one keeps its own. Only the editor's layout changes, saved in the client settings, never in the project. Pose or photo mode is left first. With the editor closed the choice is stored and the editor opens on it, without opening pose or photo mode. Answers the workspace, its mode, the tabs of the sidebar and the screen shown (editor, pose, photo or closed).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `workspace` | one of `ALL`, `SCENE`, `ANIMATION`, `EDIT`, `IMAGE` | required | Workspace to show. |
| `mode` | one of `SIMPLE`, `ADVANCED` |  | Mode of that workspace (left out: the one it had). |

### `start_recording` (Start recording)

*changes things (refused when `readOnly` is on)*

Starts recording the world the player is in, as the record key does; with 'minutes' the recording stops by itself, as the timed recording key does. Refused while a replay is open or a recording runs.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `minutes` | integer | 1 to 600 | Stops by itself after this many minutes; until stop_recording when left out. |

### `stop_recording` (Stop recording)

*changes things (refused when `readOnly` is on)*

Stops the running recording and writes it as a saved replay, as the record key does. With 'name' the replay is named at once (never over another replay: a taken name gets (2)).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string |  | A name for the replay (64 characters at most), as the naming window gives it; left out, the naming window comes up for the player as when they press the key (when the settings ask for it). |

### `save_instant_replay` (Save the last minutes)

*changes things (refused when `readOnly` is on)*

Saves the last minutes kept in memory as a replay, as the instant replay key does; needs the instant replay setting on (get_state tells). The recording keeps going.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string |  | A name for the replay (64 characters at most), as the naming window gives it; left out, the naming window comes up for the player as when they press the key (when the settings ask for it). |

### `rename_replay` (Rename a replay)

*changes things (refused when `readOnly` is on)*

Renames a saved replay, as the replay list does: its name and, when it can, its folder, so its id may change (the answer gives the new one). Never over another replay. Refused while it is open, recorded or being renamed.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `replay` | string | required | Id of the saved replay (list_replays gives them). |
| `name` | string | required | The new name, 64 characters at most. |

### `delete_replay` (Delete a replay)

*deletes files (needs `allowDestructive`)*

Deletes a saved replay for good, its recording and its edit, as the replay list does. Refused unless the player switched on 'Allow deleting files' in the MCP settings, and while the replay is open or recorded. There is no undo.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `replay` | string | required | Id of the saved replay (list_replays gives them). |

### `import_replay` (Import a Replay Mod file)

*changes things (refused when `readOnly` is on)*

Imports a Replay Mod recording (.mcpr) made on this game version as a new saved replay (never over another one), as the Import button of the replay list does. A recording of another game version is refused (packets differ between versions). The answer gives the new replay id and the import report: packets kept, packets left out by phase and name, unknown packets, warnings.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `path` | string | required | Path of the .mcpr file; a relative path is read from Replay Mod's folder (replay_recordings in the game folder). |

### `edit_marker` (Edit a marker)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a marker of the open replay, as the Markers tab does: a moment (INSTANT), a stretch of time (RANGE, with 'end'), a spot of the world (POINT, x y z) or an entity (ENTITY), with a name, a colour and a note for whoever edits next. The type follows the fields when left out. Markers the player placed are edited the same way: change them only when asked.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove` | required | add, update or remove. |
| `marker` | string |  | update, remove: id of the marker (list_markers gives them), or its exact name. |
| `type` | one of `INSTANT`, `RANGE`, `POINT`, `ENTITY` |  | INSTANT, RANGE, POINT or ENTITY. |
| `name` | string |  | Name shown on the timeline (128 characters at most). |
| `note` | string |  | Note for whoever edits the replay next (2000 characters at most). |
| `tick` | integer | 0 to 100000000 | First tick; add: the play head when left out. |
| `end` | integer | -1 to 100000000 | Last tick of a stretch; -1 makes it a single moment again. |
| `x` | number | -30000000 to 30000000 | POINT: X of the spot. |
| `y` | number | -30000000 to 30000000 | POINT: Y of the spot. |
| `z` | number | -30000000 to 30000000 | POINT: Z of the spot. |
| `dimension` | string |  | POINT: dimension of the spot, the one shown when left out. |
| `entity` | string |  | ENTITY: the entity (list_entities gives the ids), actor:<id> for an actor, or recorder for the recording player. |
| `color` | string |  | Colour: gold, orange, red, pink, purple, blue, aqua, green, white, or #RRGGBB. |
