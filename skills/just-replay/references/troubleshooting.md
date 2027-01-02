# Troubleshooting

What the server answers, what it means, what to do. Messages are quoted as the server gives them (`...` stands
for what depends on your call). A refused call changed nothing: fix the argument and call again.

## Messages of the server

| Message | Cause | Fix |
|---|---|---|
| `A square needs x, z and radius` (`ground_height`) | `radius` is required | add `"radius": 0` for one column |
| `Argument 'x' must be a whole number from -30000000 to 30000000 (got 20.5)` (`ground_height`) | block coordinates only | `"x": 20` |
| `Unknown argument 'entity'. Arguments of this tool: id, from, to, step, samples` (`get_entity_track`) | the argument is `id` | `"id": "recorder"` |
| `A free camera needs x, y and z (the eye position)` (`render_frames`) | `camera: "free"` does not use `set_camera` | give `x`, `y`, `z`, `yaw`, `pitch` in the call |
| `Argument 'camera' must be one of: auto, project, current, free (got "...")` (`render_frames`) | a camera name is not accepted here | `edit_cut` puts the camera in the film, then `camera: "project"` (the default) draws it |
| `The project has no camera keyframes to check` (`check_camera_path`) | only FOLLOW or STATIC cameras | not an error: use `check_film`; a PATH camera has keyframes |
| `Give x and z (the feet of the actor), with y or without it to stand it on the ground there` (`edit_actor_keyframe`) | a key needs both | give `x` and `z` every time |
| `No entity 'Knight' in the replay at tick 62, where the clip starts (list_entities at that tick gives the ids; an actor is also actor:<id>)` | audio `entity`, camera `target` and `lookAt` want an id | write `actor:<id>` (from `scene_state` or the answer of `edit_actor`) |
| `No entity 'Knight' in the world at the play head for 'target' ...` | same, for a FOLLOW camera | `actor:<id>` |
| `No entity 'Alex' in the replay at tick 40 (list_entities at that tick gives the ids; ...)` (`standard_shots`, with a name) | the name is not unique: a `batch` run twice makes two Alex | `scene_state` lists the actors; `undo {"steps": 1}` takes the second batch back; then the name, or `actor:<id>`, works |
| `Give x, y and z together (the eye position)` (`edit_camera` update) | a position is all or nothing | send the three |
| `A PATH camera takes 'fov' from its keyframes: edit_camera_keyframe sets it` | `fov` on `edit_camera add` of a PATH | put `fov` in each `edit_camera_keyframe` |
| `No camera has the id or name 'Sequence' (get_project with sections=cameras gives them)` | the call that makes the camera failed before | read the first failure of the `batch` |
| `Camera 'Side' is already live at tick 100: nothing to cut` (`edit_cut`) | that camera already shows at that tick | `get_project {"sections": ["cuts"]}` |
| `Argument 'action' must be one of: add, update, remove, select (got "delete")` | wrong action word | use the list in the message; `edit_actor_action` and `edit_overlay` have no `list`: read `get_project` |
| `Argument 'inAnim' must be one of: NONE, FADE, SLIDE_LEFT, ... (got "SCALE")` | name of an animation | pick one of the list |
| `Unknown argument 'id'. Arguments of this tool: action, fx, ...` (`edit_scene_fx`) | effects are named `fx` | `{"action": "remove", "fx": "<id>"}` |
| `Argument 'sections' takes a list of: overview, cameras, cuts, ...` (`get_project`) | there is no `shots` section | `get_shots` gives the storyboard |
| `'to' (60) must be after 'from' (60)` (`start_export`) | a one tick range | for a single picture use `render_export_frame` |
| `Argument 'fps' must be a whole number from 10 to 240 (got 1)` | fps limits | 10 or more |
| `Unknown argument 'from'. Arguments of this tool: every` (`check_film`) | it always checks the whole film, up to the end you gave it | call it without a range |
| `The film has no shot to check: no storyboard shot, no cut and no camera keyframe` | nothing is cut yet | `edit_cut` a camera in first |
| `The player is making an express clip: the film is out of reach until that screen is left, ...` | the person has that screen open | wait until they leave it, or ask |
| `connection: ...`, HTTP 401 or 403 | server off, wrong token | `connect.md` |

## Symptoms with no message

| Symptom | Cause | Fix |
|---|---|---|
| A frame shows only grass or sky | the camera looks at nothing, or the recorder (the only subject) is hidden: projects made by 1.4.3 to 1.4.7 hide it, the editor asks the person once whether to show it | `set_editor_view {"projectHidesRecorder": false, "hideRecorder": false}` when the recorder is the subject; else aim at your actors |
| A camera you added does not show in `render_frames` | it is not cut in | `edit_cut {"action": "add", "tick": T, "camera": "<name>"}` |
| The close cameras of `standard_shots` cut people at the edge or sit near a wall | they stand about 1.5 blocks away and are pulled in front of walls (`pulledInFrontOfWall`) | move them with `edit_camera update` (`x`, `y`, `z` together, `yaw`, `pitch`), keep the side of the line, look again |
| `camera_preset` ends inside a house, or the base is a speck | it starts from the current view; `ESTABLISHING` is pulled in front of walls | `set_camera` at a good spot first, or write `keyframes`. `check_film` and `check_camera_path` do not see a camera inside an empty room: look at `contact_sheet` |
| Presets zoom in oddly | the current view carries the lens of a photo (`fov` 24) | `set_camera` with `fov` 60 to 70 before the preset |
| The export is much longer than the film | the cut track has no end | `edit_cut {"action": "end", "tick": T}`, which also removes the cuts from there on; the answer's `trackEnd` must be your end |
| The person's screen still shows the photo, not the film | the photo scene stays open after a picture (frames and exports of the film are right) | `photo_setup {"open": false}`, or **Leave the photo scene** at the top of the editor's view |
| The export file name has `_00m15s-00m21s` added | the setting "range in file name" | `get_export` and `list_exports` give the real name |
| An export is slow | many causes | read `timings` in the answer of `get_export`: it gives the time of each step, the slowest one and the encoder used. Advise only after that |
| The video is H.264 though you asked `HEVC` or `AV1` | the graphics card cannot encode it, or the export has a size limit, `encoder: "PROCESSOR"` or `preview` | normal: H.264 plays everywhere |
| Eyebrows do not show | the setting `eyebrows` is off by default and no tool switches it | ask the person: Just Replay settings, Editor, 3D eyebrows; then `edit_face` `auto_place` and `update` with `"brows": true` |
| Floating texts of the server are in the picture | they are part of the recording | `set_editor_view {"hideFloatingTexts": true}`, or `edit_entity` for one alone. Before 1.4.9 neither works on them: frame them out, or update the mod |
| Black bars float in the picture with a shader pack | before 1.4.9, the faint background of a floating text turned black under shaders | update the mod to 1.4.9 |
| An export with recorded sounds fails at its very end | before 1.4.9, the file was thrown away when the sound was slightly shorter than the picture | update the mod to 1.4.9 |
| `list_entities` misses somebody you can see | only part of the list was given: 50 entities by default before 1.4.9, 200 since | pass `limit` 200, then ask again with `offset` at `nextOffset`, or filter by `types` or around a point |
| Memory grows by about 200 MB each time a replay opens, in a pack with KubeJS | before 1.4.9, its scripts stayed in memory | update the mod to 1.4.9; until then the person restarts the game now and then |
| `list_media_services` answers `"services": []` | no voice service set up | subtitles only, and say so |
| `scene_state` says an actor's feet are `sunk` | it sits: the feet go under the seat by the pose's lift | normal after `seat_actor` |
| The play head moves between calls | playback was left running | `set_playback {"playing": false}` before looking at a tick |
| The game quit after `close_replay` | a scene job started it | normal for a job; a normal session goes back to the title screen |
