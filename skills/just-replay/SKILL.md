---
name: just-replay
description: Drive Just Replay, the Minecraft replay mod, through its built-in MCP server to make videos and pictures from a recorded replay - open a replay, plan shots and cameras, place, pose and animate actors, add lights, text, effects, music and subtitles, make transparent photos, pose actors with ready emotes, play the character to shoot a new scene, export in the right format for where it will be seen (YouTube, TikTok, Discord, the person's own screen) and check the result. Also helps set the mod up - connect the assistant (Claude Code, Claude Desktop, Codex, any MCP client), FFmpeg, which settings to use, and common problems (no MCP badge, black video, slow export, missing chunks). Use it whenever someone asks for a Minecraft cinematic, a replay edit, a trailer, a thumbnail or a still made with Just Replay, says "help me configure Just Replay" or asks about its settings, mentions the justreplay MCP server or its tools, or has a problem with Just Replay.
---

# Just Replay through MCP

Just Replay records Minecraft and replays it in an editor (cameras, actors, effects, audio, export). The game can run
a local MCP server, so you can see the replay (frames as pictures, entities, blocks) and drive the editor with tools.
Every change goes through the same code as the editor: it is saved at once and undoable (`undo`, Ctrl+Z).

This skill is written for Just Replay **1.4.6** (`get_state` gives the version of the mod that answers). With an older
mod some tools below are missing; with a newer one, `tools.md` may lag: trust what `tools/list`
returns.

Files of this skill:

- `references/connect.md`: switching the server on, the token, client configuration (Claude Code, Claude Desktop,
  Codex, others), the scene job that keeps a replay open, troubleshooting. Read it when the tools are not there yet.
- `references/tools.md`: every tool with its arguments, generated from the mod's code. It is long: search it for
  ``### `tool_name` `` instead of reading it whole. Trust it over this page when they differ.
- `references/examples.md`: six complete films from the simplest to the richest (a shot around the player with a
  title, a dialogue in shot and reverse shot with voices and subtitles, a fight with slow motion and bullet time, a
  posed photo, a music clip, a vertical thumbnail), each with its calls in order, its checks and the result to expect.
  Start from the closest one.
- `references/emotes.md`: the 222 ready emotes of `emotes/` (`af_*.json`): how to put them in the game and play them on
  an actor, and which one to use to talk, listen, react, sit, fight, fall or celebrate.
- `references/recipes.md`: shorter recipes (trailer to music, particle text and light, a camera that follows a mob,
  lights by hand, retiming, filming a new scene with the player) and the video format for each place it is seen.
- `references/setup.md`: first use, the questions to ask, settings profiles, where to change them, common problems
  and the safety rules. `references/settings.md`: every setting, generated from the mod's code.

## First use and settings

When the person wants help to set the mod up, asks which settings to use or has a problem, follow
`references/setup.md`: see what is there (`get_state`, `get_screen`), connect, check FFmpeg, ask at most four
questions, propose settings with a reason each, apply only after a yes, then a short test. Someone who only asks
for a film skips the questions. Never ask for the token, and never switch on deleting files or driving the player
without a clear yes.

## First: is the server there?

If no `just-replay` tool (`get_state`, `render_frame`...) is available, the server is not connected: follow
`references/connect.md`, or tell the person what to switch on. Never guess a token and never print one back.

Then always start with `get_state`: it says whether a replay is open, the play head, the length, whether an export
runs, the screen shown and the game version.

## Units and conventions (get these right, most mistakes come from here)

- Time is in **ticks, 20 per second**. 5 seconds = 100 ticks. Most tools also accept or answer text like `1:02.5`.
- Yaw 0 looks south (+Z), 90 west (-X), 180 north, -90 east. Positive pitch looks **down**. `fov` is vertical, in
  degrees.
- Cameras are placed by their **eye**; actors by their **feet**. `get_project` stores camera keyframes by the feet,
  1.62 blocks lower: do not copy those numbers into `set_camera` without adding 1.62.
- Entities are named by `ref`: `recorder` (the player who recorded), `actor:<id>` (an editor actor) or a UUID.
  Prefer `ref` over the numeric id, which changes when the editor rebuilds an actor.
- A call with a wrong argument changes nothing and says what to fix: read the message, correct, call again.
  An argument that does not apply to the `action` is refused too. The message names the argument, what it takes and
  what it got: `Argument 'yaw' must be a number from -360 to 360 (got 400)`; an unknown name lists the names the tool
  takes.
- An answer with `unusedArguments` names arguments the tool knew but did not use for this call (an option of another
  action, `waitSeconds` without `wait`): the call did not do what those asked. Check before going on.
- Argument names are camelCase. Old snake_case names still work but are deprecated, never give both: `fade_in`,
  `fade_out` (now `fadeIn`, `fadeOut`), `stretch_keys` of `set_range` (`stretchKeys`), `key_mode` (`keyMode`),
  `aim_at` (`aimAt`). Action values such as `set_range` or `stretch_keys` stay as they are.

| What | Unit | Names |
|---|---|---|
| Time | whole ticks, 20 per second | `tick`; `from`/`to` for a stretch a tool reads; `start`/`end` for an element's span |
| Place | blocks | `x`, `y`, `z`, points `[x, y, z]` |
| Angle | degrees | `yaw`, `pitch`, `roll`, `fov` |
| Picture | pixels | `width`, `height` |
| Wait | seconds | `waitSeconds` (with `wait`) |

## The usual workflow

1. **Find and open the replay.** `list_replays` (with `query`), then `open_replay {"replay": "<id>"}`. If the
   answer says other mods were used, ask the person or pass `force: true` when they agreed. If a replay is already
   open and it is the right one, keep it.
2. **Look before you edit.** `get_project` (summary) shows the existing edit. `list_markers` gives the person's own
   notes ("best moment", "wide shot here"): they often say what is wanted. `list_entities` / `get_entity` /
   `get_entity_track {"id": "recorder"}` tell where the subject is and how it moves over the shot; `ground_height`
   gives the terrain for placing actors and low cameras (`belowY` for the ground under an arch, a roof or a bridge).
3. **Plan the shot on paper first**: range (`from`, `to` in ticks), subject, camera move, what text or sound goes
   where. Keep the person's existing edit unless asked: add a new camera instead of rewriting theirs.
4. **Build the camera.**
   - Ready-made moves: `camera_preset` (`ORBIT`, `CRANE`, `TRAVELLING`, `DOLLY_ZOOM`, `ESTABLISHING`) with
     `subject` (a point `[x, y, z]`, not an entity: take the subject's position from `get_entity` and add about
     1.5 for a player's eyes), `tick`, `duration` (ticks, 100 by default), `degrees`, `radius`, `height`. It builds
     the move from the current view, adds a new PATH camera and selects it: the quickest route to a good orbit.
     The subject point stays fixed: when the subject walks during the shot (check `get_entity_track` over the
     range first), pick a stiller range or use a FOLLOW camera instead: `edit_camera {"action": "add", "type":
     "FOLLOW", "target": "<entity id>", "followMode": "ORBIT", "orbitSpeed": 72, "distance": 5, "height": 0.5}`
     turns 360 degrees in 5 s around the subject wherever it goes.
   - By hand: `set_camera` to place the view (`lookAtEntity`, `lookAt`), then `edit_camera_keyframe {"action":
     "add", "tick": T}` takes the current view as a keyframe; or give `x, y, z, yaw, pitch` in the call.
     To bend the path between keyframes, `edit_camera_keyframe {"action": "update", "tick": T, "handleOut":
     [0, 4, 0]}` pulls the curve leaving that keyframe 4 blocks up (CATMULL_ROM curve only).
   - Several cameras: `edit_cut` places cuts and transitions; or write a whole storyboard (step 7).
   - Aim a camera at something: `studio_edit {"action": "create", "type": "camera_target", "camera": "<camera>",
     "x": .., "y": .., "z": .., "tick": T}` gives it a target cube it keeps looking at; `{"action": "attach", "id":
     "<target id>", "entity": "actor:<id>"}` makes the target follow a mob or an actor (`detach` leaves it where it
     is). `camera_view {"action": "enter", "camera": "<camera>"}` shows the person what that camera sees, `leave`
     gives their view back; `lock` makes their view move the camera, so only use it when asked.
   - Then `check_camera_path {"camera": "project"}`: a path that goes through blocks shows dirt on screen.
     Fix the stretches it reports (raise or move the keyframes) and check again.
   - Build a scene in one `batch` with `"state": true` (actors, keyframes, actions, cameras or `create_shots`):
     one undo step, and the answer carries `scene_state` (each actor's `feet`, `onScreen`, `keyIssues` with the
     `fix` value, `problems`). Give actors `x` and `z` without `y` to stand them on the ground. `"trial": true`
     shows the result of a batch and puts the project back. `scene_state {}` alone sums up what is there before
     you start. Guide: "Building a shot step by step" in `docs/MCP.md`.
5. **Check the framing with pictures**, not with numbers: `render_frames {"ticks": [start, middle, end]}` draws
   several frames in one pass (much cheaper than several `render_frame`). Look at them. Is the subject in frame,
   not too small, not hidden? Adjust and look again. Never export a shot that a check frame shows wrong: fix it
   first, a draft that misses its subject wastes the whole render. `project_to_screen` tells where a point or entity lands on
   the picture when you need to aim precisely, and whether a block hides it (`visible`, `blockedBy`). A frame takes a few seconds on a good graphics card but can take a
   minute or more on a weak one: if the call times out on your side, the game was still drawing, not broken. Do not
   skip the check: ask again with one tick and a small `width` (320), and tell the person to raise the client's
   tool timeout (`references/connect.md`).
6. **Dress the scene** (only what was asked):
   - Titles and captions: `edit_overlay` with `anchor: "SCREEN"` (`screenX`, `screenY` 0 to 1, `screenSize`,
     `inAnim`/`outAnim`, `start`/`end` ticks), or `titles` of `create_shots` (`title`, `lower_third`, `chapter`).
   - Actors: `edit_actor` (`type` `player`, a mob id, `model`, or `object` for a lone item or block from `mainHand`
     with a `spin`; `skin`, equipment slots, `visible` keys with an `effect`), `edit_actor_keyframe` for where it stands over time, `edit_actor_action` for swings, sitting,
     waving, walking to a spot, emotes (`list_emotes`); `give_action_to_group` copies one of them to a crowd, each
     actor a little later (`spread`, `variation`, `seed`). Pose limbs with `set_pose_key`, aim a hand at a point
     with `solve_ik`, reuse poses and animations (`list_animations`, `apply_pose`, `apply_animation`). Turn pose
     keys into an emote any actor plays with `save_emote` (then `CUSTOM_EMOTE` with its id); `edit_emote`,
     `rename_emote`, `delete_emote` manage them, and a name already taken is never replaced without `overwrite`.
     The skeleton of a part (`set_part_rig`: pivot, `EULER` or `QUAT` rotation, `inherit`, locked channels) changes
     how it turns; `list_parts` first, and `mirror_pose` copies or swaps left and right.
     Fastest on player models: `animate` plays ready gestures (`list_animations` -> `gestures`: wave, point,
     arms_crossed, hands_on_hips, sit, carry, talk...) or library animations on several actors in one call, as
     timed layers that go pose to pose; `preview_pose` shows the result from several angles in one picture and
     `check_animation` lists collisions, limits, jumps and sliding feet. Axes: y down, face toward -z, rest 0;
     negative `rx` swings a limb forward and up, positive `rz` lifts the right arm out (left: negative), forearms
     bend with negative `rx`, lower legs with positive `rx`, `tw` rolls a limb. `set_pose_key` refuses an angle past
     a joint limit or a key that puts a part inside another, saying why and the nearest good value.
     To try a gesture or an animation away from the project first, `open_animation_lab` opens a test scene of its
     own (actors with any skin of the skins folder or a `copy` of a replay actor; chair, bench, block, step, table),
     `lab_render` shows it from the front, side, top and three-quarter in one picture (`step` under 1 for slow
     motion, `overlays` skeleton, collisions, feet, hands; `angles` for the numbers), `lab_check` lists collisions,
     limits, sliding feet, props and overlapping actors with their frame, `lab_save` keeps it in the library and
     `close_animation_lab` goes back with the replay and the project untouched.
   - Recorded entities: `edit_entity` hides, moves, scales, mutes or reskins them. The recording player is hidden
     in projects made since 1.4.3: `set_editor_view {"projectHidesRecorder": false}` shows it again,
     `{"hideRecorder": true}` hides it for this session only.
   - Light: `edit_light` (spot or point light, `aimAt`, `values.intensity`, `cone`; `aim: "TARGET"` with
     `aimTarget` and `aimPart: "HEAD"` keeps it on an actor's head as it moves, `aim: "POINT"` with `aimPoint` on a
     spot; `values.flicker` blinks a second for a failing lamp, the same on every export; `values.beam` 0 to 1 shows
     the cone in the air), at most 16 drawn at
     once, mood with `set_world_mood` (sky and fog colour) and `set_world` (time, weather).
   - Effects: `edit_scene_fx` (`PARTICLES`, `PARTICLE_TEXT` writes words in particles, `SHOCKWAVE`, `COLLAPSE`...),
     `edit_effect` for grading and post effects (`FLASH`, `FADE`, `POWER_CUT` for a lightning flash, a fade to black or a
     blinking power cut at a tick), `set_effects` for fades in and out of the export.
   - Sound: `edit_audio_clip` places a file of the audio folder (`list_files {"kind": "audio"}`) or a game sound
     (`file: "sound:minecraft:..."`), heard everywhere or from a place: `position` [x, y, z] or `entity` (it follows
     it) makes it louder near the camera and panned to its side of the picture; `detect_beats` then `snap: "beat"` on cuts and keyframes syncs to music;
     `edit_subtitle` adds subtitles (`options` with `safeArea: true` for phone videos); `import_script` lays a whole
     script (`Name: line`, `[shot]`, `(Name: wave 2)`) as subtitles, dialogue clips on the actors and markers; `set_audio_mix` sets the recorded sound under the music, lowers the music under voices (`duckMusic`, voice tracks marked with `edit_audio_track` `voice`) and sets the loudness of exports (`loudness`, -14 LUFS suits video sites).
     `generate_media` makes a voice, an effect, music or a picture with a service the player set up (`list_media_services`;
     it costs the player credits: only when asked, several lines in one `batch`) and places it like an imported file.
   - Move anything that has a place: `studio_objects` lists every object of the edit (effects, overlays, cameras
     and their points, actors, entities, markers...) with its id and transform; `studio_edit {"action":
     "set_transform", "id": .., "x": ..}` moves, turns or scales it with the editor's transform tool rules. On
     something animated, `keyMode` picks `at_tick` (key at the tick, the default), `current_key` (just the key in
     effect) or `shift_all` (the whole animation); no key is ever removed. `lock` protects an object the person
     placed by hand.
   - Make things move together: `studio_edit {"action": "set_parent", "id": <light>, "parent": <emitter>}` makes the
     light follow the emitter without jumping; `new_collection` + `set_collection` group objects, and `hide` or
     `lock` on `collection:<id>` acts on the whole group in the editor. `studio_objects {"tree": true}` shows it.
   - Timing: `timeline_tracks` reads the timeline row by row (blocks and their keys); `timeline_edit` moves blocks
     together (`move` with `ids` and `delta`), sets their range and fades, splits them, and moves, stretches or
     aligns keys. One call is one undo step.
   - 2D layers over the film (Edit and effects tab): `edit_composition {"action": "add"}` makes the film's
     composition (game picture at the bottom); `edit_comp_layer` adds solids, shapes, texts and adjustment layers
     (top = index 0), `edit_comp_effect` puts blurs, glows or colour effects on them; `list_compositions` reads it all.
     Values of a keyed property go in as keys at `tick`. Exports and `render_frame` carry the composition.
7. **Scripted scenes in one call**: `create_shots` writes shots (with camera presets, keyframes or a static
   camera), actors, scene effects, titles and sounds as one undoable step. One mistake refuses the whole call,
   nothing half done. `render_preview` renders the film small to review it, `export_film` the real one.
   `export_film {"aspects": ["16:9", "9:16"], "loudness": -14}` writes one film per format (the second waits in the
   export queue) at the level video sites play. With no cut track, `start_export` also follows the shots when they
   follow each other in the replay. If `get_sequence` or `get_export` says `soundMissing`, read `warnings`: the clips
   are on the timeline but nothing is heard.
   For two people talking, `standard_shots {"subjects": ["actor:<a>", "actor:<b>"], "from": .., "to": ..}` places
   the wide shot, two-shot, over the shoulder and close-ups for you, all on one side of the line between them; keep
   `ruleKept` true (a `crossings` entry names the cut that flips them) and look at the result with `contact_sheet`.
   `"focus": true` keeps each single and close-up sharp on its person; on any camera `edit_camera {"focusOn":
   "actor:<id>"}` does the same and `"handheld": "walking"` gives it a carried feel.
   To rewrite the whole edit at once (applying a film you planned, or starting over), do not replay hundreds of edit
   calls: `get_project {"detail": "raw"}` gives the `project.json`, change it, check it with
   `replace_project {"project": {...}, "dryRun": true}`, then call it again without `dryRun`. It is all or nothing,
   one undo step, and answers how many cameras, cuts, actors... were there before and after.
   **Review before exporting.** `check_film` looks over every shot and lists what a viewer would notice (two people in
   one skin, something inside a head, the camera in a block or an entity, the subject hidden behind blocks, people
   passing through each other, feet in the ground or on air, someone popping up or vanishing in view, missing
   terrain), with the shot and ticks. Run it before every export and fix what it finds, or tell the person what is
   left and why. Then `contact_sheet` gives one picture with the start, middle and end of every shot: look at it to
   judge the whole cut at once (framing, order, a shot that shows the wrong thing) before spending a long render.
8. **Export**: `start_export {"from": A, "to": B, "name": "...", "resolution": "FULL_HD_1080", "fps": 30}`
   (without `from`/`to` it exports the cut track or the selected camera's keyframes). Pick the size and fps from
   where the video will be seen, then the screen (`get_screen`): `aspect` for the shape (`"VERTICAL"` for 9:16),
   `maxSizeMb` for a file size limit, table in `references/recipes.md`, section 10. Then call
   `get_export {"wait": true}` (it answers when the export is done or after 25 seconds) until `done` is true, or the
   state is `failed`/`cancelled`. `active: false` at 100 % is not the end: the parts are joined and the sound added
   (`finishing`); only `done: true` means the file is complete, and `soundMissing: true` that it has no sound. Films and sequences
   (`export_film`, `start_sequence_export`): `get_sequence`, same states. A first percent of 0 for a while is normal
   (chunks load before the first frame). An export renders every frame for real: count roughly the shot length times
   ten on an average PC, much more on a weak one; use `HD_720` for drafts. Stay with it until it ends and report
   the real file and length; if your client cannot wait that long, say the export is still running, give the
   expected file and tell the person how to check it (`get_export` / `get_sequence`, or the export folder).
   An export that a crash stopped is listed by `list_exports` under `interrupted`: `resume_export` goes on from
   its last resume point. Several exports in a row: `start_export` with `queue: true` for each, then follow them
   with `get_export_queue` (one runs at a time; `cancel_queued_export` takes one back).
9. **Check the result** and tell the person the file name and what you did. Videos land in the `justreplay/exports/`
   folder of the game directory (`.minecraft` for a normal install, another folder for a modpack launcher or a
   development run): `get_sequence` gives the full path, `list_exports` the name, size and date. Do not guess the
   path. If they dislike it, `undo {"steps": n}` takes the edit back.

## Good practice

- **Batch**: many small calls cost round trips. `batch` runs up to 50 calls in order in one request (each checked
  as if alone; `stopOnError` to stop at the first failure). Use it for sets of keyframes, overlays or actor
  changes. Never write hundreds of single calls where one `batch`, one `create_shots` or one preset does it.
- **Pictures**: `render_frames` for several ticks at once (16 drawn per call; more come in pages through
  `remaining` or `nextFrom`), 640 px wide is enough to judge framing. A free or current camera wears the effects of
  the camera the film shows at that tick (`effects: "cut"`); `effects: "none"` or a camera's id or name chooses others.
  `contact_sheet` shows the whole film (up to 16 shots, three frames each) on one picture; past 16 shots (or with `frames`
  `one`) it shows one frame per shot for up to 48 shots, and `nextShot` says where the next sheet starts for a longer episode.
- **Long tracks**: `get_entity_track` gives at most 500 samples a call; a longer stretch comes in pages: call again
  with `from` = `nextFrom` until it is absent.
  `warmup` (default 10 frames, then it waits for chunks in view) matters after a big camera jump: a frame with
  missing terrain or `warmup.ready: false` needs a bigger `warmup`, not a new camera.
- **Chunks and distant terrain**: exports wait for chunks after cuts and jumps by themselves (`settleOnCuts`, on by
  default) and for Distant Horizons LODs of each shot. A first frame with holes in a preview is usually loading,
  not a broken scene.
- **Read before writing**: `get_project` with `sections` for just the part you change; ids from answers, not
  guessed. Edit tools find things by id, or by exact name when only one thing has it.
- **Keep the person in control**: change their cameras, markers and actors only when asked; add your own, named
  clearly. Leave a marker (`edit_marker`) with a note of what you made when it helps them find it.
- **Long jobs**: exports take a while (real rendering). `get_export {"wait": true}` waits up to 25 seconds for the
  end by itself: just call it again until `done`. `get_sequence` answers at once: poll it every 10 to 30 seconds when
  your client can pause between calls (Claude Code accepts a short `sleep 20` but refuses longer standalone sleeps);
  otherwise just call again, a few dozen polls are fine for a short film. `get_export` answers `remaining` once frames are drawn: use it to space the polls. A frame can take up to 60 seconds while
  chunks load, `render_frames` up to four minutes.
- **Subject points**: a `subject` or `lookAt` point aims the camera at that exact point. Positions from
  `get_entity` and `list_players` are the feet: add about 1.5 for a player's face, in `camera_preset` and in the
  camera presets of `create_shots` alike.
- **Photo mode** (`get_photo`, `photo_setup`, `photo_render`, from 1.4.0): `photo_setup` chooses subjects
  (`actor:<id>` or a UUID, never `recorder`), camera (or `frame: true`), format (`LANDSCAPE`, `PORTRAIT`, `SQUARE`,
  `FOUR_FIVE`, `THUMBNAIL`...), background (`TRANSPARENT`, `SOLID`, `GRADIENT`, `WORLD`), light rig (`lights`), grading,
  depth of field and output (`PNG`, `SEQUENCE`, `WEBM` with alpha, `GIF`); `photo_render` writes the picture or
  short animation into the photo folder of the exports, `get_photo` tells when it is written. `save_photo_preset`
  and `apply_photo_preset` keep a look. `photo_lights` places lights by hand: `editable` turns the rig into lights
  that stay where they are, `add` with `position` and `aimPoint`, `update`, `remove`, and `copy_to_scene` puts them
  into the film as projected lights (they are saved in the preset). Without photo tools, a transparent still is a one
  frame `start_export` with `format: "png"` and `transparent: true`.

## Quality rules

A film that looks clean is made of checks, not of luck. Follow these every time.

1. **No camera in a block or in an actor.** `check_camera_path {"camera": "project"}` for the path (it must come back
   `clear`), `check_film` for the rest (`camera_in_block`, `camera_in_entity`). A fixed camera: `get_block` at its
   eye and one block above and below shows air. Close shots stand at least a block and a half from the face. Move the
   camera, not the actors, to fix it.
2. **Durations that fit their blank.** A line (subtitle or voice) ends before the next one and before the cut that
   follows it, about 5 ticks earlier. A subtitle lasts at least 30 ticks and about one second for every 15
   characters. A title with `fadeIn` and `fadeOut` shows its full text for at least a second. A shot lasts at least
   20 ticks unless it is a beat cut. An emote's `duration` is the length of the speech or gesture it goes with;
   chain the next action at the tick where it ends. Read the real length from the answer of the tool that made the clip
   (`generate_media`, `detect_beats`, `list_emotes`), do not assume it.
3. **Safe defaults.** 16:9, `FULL_HD_1080`, 30 fps (60 for a music clip or fast action, and only if the computer
   keeps up: `get_screen`), no motion blur unless asked (`0.3` to `0.5` when it is), one grade at most, fades of 8 to
   12 ticks at both ends, titles in the lower or upper fifth and never closer than 5 % to an edge, subtitles with
   `burnIn` and `safeArea`, sound brought to -14 LUFS for video sites. Draft at `HD_720` first on anything over 10
   seconds. Ask before changing a setting of the person's.
4. **Actors stand on something.** Leave `y` out so the feet go on the ground, a seat comes from `seat_actor`, a walk
   from `walk_actor`; two actors never share one skin (`same_skin`) or one spot (`overlap`). Props are `mainHand`
   and `offHand`. Hold emotes keep their last pose until their action ends: end them on purpose.
5. **Verify before you export.** `scene_state` after building, `check_film` over the whole edit, `contact_sheet` for the
   order and the framing of every shot, `render_frames` at the start, middle and end of a shot, `render_preview`
   for the motion and the cuts. A defect found in the preview costs seconds; found in the export it costs the render.
   Do not export while a check reports something you have not understood.
6. **Place the sound last.** Cuts and speed keys first, then the clips and the mix: a line placed before a retime
   drifts. After the export, `get_sequence` or `get_export` must say `done` and not `soundMissing`.
7. **Keep the session light.** Each look at another tick (`render_frame`, `get_entity` at a `tick`, `scene_state`,
   `ground_height`) jumps there and comes back, which rebuilds the world from a checkpoint. Ask for all the ticks of
   a check in one `render_frames`, keep to a few passes per shot, and do not look at the same tick again after a change
   that cannot have moved it. On a long session watch `get_screen` (`javaFreeMemoryMB`): when it gets low, or after
   dozens of seeks back, `close_replay` and `open_replay` again (the edit is saved at once) to free the world.
8. **Restart before the big export.** After many rebuilds (a long session, hundreds of check frames, repeated reloads
   of a replay with shaders or many mods) the game holds on to memory and shader state. Before a long or final export
   ask the person to restart the game and reopen the replay: `get_state` first, then the checks again, then
   `start_export`. Never restart it yourself, and never while an export runs.
9. **One change at a time you can undo.** `batch` for a set of related edits, `undo {"steps": n}` for a wrong one. Keep
   the person's own cameras, markers and actors: add yours, named clearly.

## Known limits

- **Picture sizes.** `render_frame` and `render_frames` draw 640 pixels wide by default and at most 1280 a side and
  1280x720 in all: a bigger size is scaled down, so ask for the ratio you export (`405x720` for 9:16, `720x720` for
  1:1). At most 16 frames and 8 MB a call; the rest comes in pages. `contact_sheet` cells are 120 to 320 pixels wide.
  `render_export_frame` gives the real export size, and photos go up to 16384 a side.
- **Soft check frames.** A frame wears the effects of the camera live at that tick (blur, depth of field, grade,
  vignette), so a check frame can look soft because of an effect. `effects: "none"` draws it clean, and a camera's id
  or name tries another look.
- **Particles.** They spawn only while the replay plays or exports: a paused `render_frame` shows none (a sharp
  `PARTICLE_TEXT` is the exception), so judge them on a preview. A close particle can fill the screen: set
  `max_screen` (percent of the frame height, 0 means no limit) to 4 to 8 on a burst the camera will be near. With the
  `BEAM` shape a `velocity` of 0 leaves the particles standing along the line; give a positive `velocity` to make
  them run toward the far end.
- **Speed.** Speed keys go from 0.1 to 8: 0 does not exist. For a stopped picture use a freeze
  (`edit_speed add_freeze`, bullet time with `orbit` and `push`).
- **Lights.** At most 16 are drawn at once, the nearest and brightest ones.
- **Emotes.** The legs of an emote do not follow a path (play it standing or accept sliding), lying poses turn the body
  at its feet, and the arms of some emotes cross the head: `references/emotes.md`, known problem.
- **Same name, same thing.** Argument names are camelCase; old snake_case names work but are deprecated.

## Limits and safeguards

- **Read only** (`mcp.readOnly`): every change is refused, reads keep working. Say so instead of retrying.
- **Deleting files** (`delete_replay`, `delete_export`, `discard_export`) needs **Allow deleting files**
  (`mcp.allowDestructive`, off by default). Never ask for it unless the person wants files gone.
- **Playing the player's character** (`drive_*` tools): off until the person switches on *Let AI assistants drive my
  player* (`drive.allowDriving`). It presses the same keys a person does, at normal speed: no flying, no teleport.
  It never runs while a replay is open. On a multiplayer server, that server's rules on bots and automation apply:
  warn the person and do not drive there unless they confirm the server allows it. They take control back with any
  key, the mouse, Esc or Backspace.
- **Live photo** (`live_photo`): opens the photo mode on the running game with the player as subject. It needs the
  same *Let AI assistants drive my player* switch as the drive tools. On a multiplayer world its camera stays within
  4 blocks of the player and only what the player saw is drawn, on every server: no wider shot is possible there.
- Opening a replay is refused while the person is in a world of their own, recording or exporting: ask them.
- `close_replay` goes back to the title screen; do not close a replay the person is working in unless asked.
- Never rewrite the files of a replay by hand (`stream.bin.gz`, `index.bin`): the stream is cut in blocks that the
  index points to, and a stream that does not match its index is refused. Edit through the tools.
- The server only listens on 127.0.0.1 and needs the token. It cannot be reached from another computer.
