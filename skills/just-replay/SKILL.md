---
name: just-replay
description: Drive Just Replay, the Minecraft replay mod, through its built-in MCP server to make videos and pictures from a recorded replay - open a replay, plan shots and cameras, place, pose and animate actors with faces and eyebrows, add lights, text, effects, music and subtitles, make transparent photos, pose actors with ready emotes, play the character to shoot a new scene, export in the right format for where it will be seen (YouTube, TikTok, Discord, the person's own screen) and check the result. Also helps set the mod up - connect the assistant (Claude Code, Claude Desktop, Codex, any MCP client), FFmpeg, which settings to use, and common problems (no MCP badge, black video, slow export, missing chunks). Use it whenever someone asks for a Minecraft cinematic, a trailer, a funny scene, a replay edit, a thumbnail or a still made with Just Replay, says "help me configure Just Replay" or asks about its settings, mentions the justreplay MCP server or its tools, or has a problem with Just Replay.
---

# Just Replay through MCP

Just Replay records Minecraft and replays it in an editor (cameras, actors, effects, audio, export). The game can run
a local MCP server: you see the replay as pictures and drive the editor with tools. Every change goes through the
editor's own code, is saved at once and can be undone (`undo`).

Written for Just Replay **1.4.9** (`get_state` gives the version that answers). On an older mod some tools are
missing; on a newer one trust what `tools/list` returns.

## Making a film

1. **Understand the request.** What is shown, how long, where it will be seen (screen shape and size: `references/
   workflow.md`, `recipes.md` section 10), with music or not, which characters. Nobody may be there to answer: pick the
   sensible default, say it in the final message. A request for a "fight" or a "sketch" on a replay that has none means
   staging actors (examples 3 and 8), not hunting for the scene; a vertical film is the same film shot from farther
   away (`directing.md`, "Vertical"). Positions in the examples are samples: take the ground and the places from
   your replay.
2. **Look at the replay.** `get_state` first (version, replay open?). `list_replays`, `open_replay`. Then `get_project`,
   `list_markers` (the person's notes),
   `find_highlights` (deaths, bosses, explosions, fights, found for you and marked on the timeline),
   `get_entity_track` of who moves, `ground_height` (it needs `radius`), and a few
   pictures: `render_frames` with a free camera (`camera: "free"` needs `x`, `y`, `z`). Find the place and the moment
   before planning.
3. **Plan the shots** on paper: a line per shot with its ticks, size, camera, what happens, how it cuts. Read
   `references/directing.md`. Check that the total is the length asked.
4. **Build** with as few calls as possible: one `batch` (up to 50 calls, `"state": true` for the answer to carry
   `scene_state`), `create_shots` for a whole scripted film, `standard_shots` for two people, `camera_preset` for a
   move. Start from the example closest to the request in `references/examples.md`.
5. **Check in pictures, not in numbers.** `scene_state`, `check_film`, `check_camera_path`, then `contact_sheet` and
   `render_frames` at the start, middle and end of each shot, and look at them. Fix, look again. A defect found in a
   draft costs seconds; found in the export it costs the render.
6. **Export and report.** `start_export` with `"preview": true` for a quick draft (`HD_720` for `export_film`), then the
   real size. Wait for `done`.
   Tell the person the file, its length and size, what you assumed, and what is not perfect.

## Which file to read

Read the one line that matches, not the whole folder. The tool files list every argument and are long: open the one
theme you need.

| You need to | Read |
|---|---|
| Start from a finished film (1 shot with a title, 2 dialogue, 3 fight, 4 photo, 5 music clip, 6 vertical cover, 7 trailer of a build, 8 comic scene, 9 one long shot) | `references/examples.md` |
| Decide shots, rhythm, light, jokes, gestures | `references/directing.md` |
| The long form of each step, with the traps of each tool | `references/workflow.md` |
| An error message, or a picture that is wrong | `references/troubleshooting.md` |
| An emote for talking, listening, sitting, fighting, partying | `references/emotes.md` |
| Short recipes and the format for each place a video is seen | `references/recipes.md` |
| The arguments of a tool | `references/tools.md` (index), then one file of `references/tools/` |
| A setting of the mod | `references/settings.md` |
| Connect the assistant, the token, a game with no one at the keyboard | `references/connect.md` |
| First use, which settings to propose, common problems | `references/setup.md` |

Tool files: `look` (state, project, entities, pictures, checks), `replays` (open, play, undo, record, batch), `cameras`
(cameras, cuts, `standard_shots`, framing), `actors` (actors, walk, seat, emotes, models), `animation` (poses, gestures,
faces, expressions), `lab` (animation lab), `effects` (lights, particles, flashes, sky), `overlays` (titles, 2D layers,
move any object), `audio` (sound, beats, voices, subtitles), `montage` (shots, speed, timeline, review), `export`,
`photo`, `drive` (play the character).

## Units and conventions (most mistakes come from here)

- Time is in **ticks, 20 per second**. 5 seconds = 100 ticks. Most tools also accept text like `1:02.5`.
- Yaw 0 looks south (+Z), 90 west (-X), 180 north, -90 east. Positive pitch looks **down**. `fov` is vertical, degrees.
- Cameras are placed by their **eye**; actors by their **feet** (`edit_camera` and `set_camera` take the eye, their
  answers and `get_project` show the feet). `get_project` stores camera keyframes by the feet,
  1.62 blocks lower: add 1.62 before giving those numbers to `set_camera`.
- Tools that look at one entity (`get_entity`, `get_entity_track`) take `id`, not `entity`. `ground_height` takes whole
  numbers for `x` and `z`, plus `radius`.
- Entities are named by `ref`: `recorder` (the player who recorded), `actor:<id>` (an editor actor) or a UUID. Audio
  `entity`, camera `target` and `lookAt` want that form; the plain name works in `actor` arguments only.
- A call with a wrong argument changes nothing and says what to fix: read the message, correct, call again. An answer
  with `unusedArguments` names arguments the tool knew but did not use for this call: check before going on.
- Argument names are camelCase (`fadeIn`, `stretchKeys`, `keyMode`, `aimAt`); old snake_case names work but are
  deprecated, never give both.

| What | Unit | Names |
|---|---|---|
| Time | whole ticks | `tick`; `from`/`to` for a stretch a tool reads; `start`/`end` for an element's span |
| Place | blocks | `x`, `y`, `z`, points `[x, y, z]` |
| Angle | degrees | `yaw`, `pitch`, `roll`, `fov` |
| Picture | pixels | `width`, `height` |
| Wait | seconds | `waitSeconds` (with `wait`) |

## Quality rules

A film that looks clean is made of checks, not of luck.

1. **No camera in a block or in an actor.** `check_film` (`camera_in_block`, `camera_in_entity`) and, for keyframed
   cameras, `check_camera_path {"camera": "project"}` (it must come back `clear`). Neither sees a camera inside an
   empty room: `contact_sheet` does. Close shots stand at least a block and a half from the face. Move the camera, not
   the actors.
2. **Durations that fit their blank.** A line (subtitle or voice) ends before the next one and about 5 ticks before the
   cut that follows. A subtitle lasts at least 30 ticks and about one second per 15 characters. A title with fades
   shows its full text for at least a second. A shot lasts at least 20 ticks unless it is a beat cut. An emote's
   `duration` is the length of the speech or gesture it goes with; chain the next action where it ends. Read real
   lengths from the answers (`generate_media`, `detect_beats`, `list_emotes`).
3. **Safe defaults.** 16:9, `FULL_HD_1080`, 30 fps (60 for music or fast action, if the computer keeps up:
   `get_screen`), no motion blur unless asked (`0.3` to `0.5`), one grade at most, fades of 8 to 12 ticks, titles in
   the lower or upper fifth and 5 % from an edge, subtitles with `burnIn` and `safeArea`, sound at -14 LUFS for video
   sites. Draft with `"preview": true` first on anything over 10 seconds. Ask before changing a setting of the person's.
4. **Actors stand on something.** Leave `y` out so the feet go on the ground, a seat comes from `seat_actor`, a walk
   from `walk_actor`; two actors never share one skin (`same_skin`) or one spot (`overlap`). Props are `mainHand` and
   `offHand`. Hold emotes keep their last pose until their action ends: end them on purpose.
5. **Verify before you export.** After building: `scene_state`, `check_film`, `contact_sheet` (order and framing of
   every shot), `render_frames` at the start, middle and end of a shot, `render_preview` for motion and cuts. Do not
   export while a check reports something you have not understood.
6. **Place the sound last.** Cuts and speed keys first, then clips and mix: a line placed before a retime drifts.
   After the export `get_sequence` or `get_export` must say `done` and not `soundMissing`.
7. **Keep the session light.** Each look at another tick (`render_frame`, `get_entity` at a `tick`, `scene_state`,
   `ground_height`) jumps there and back, which rebuilds the world from a checkpoint. Ask for all the ticks of a check
   in one `render_frames`, and do not look again at a tick a change cannot have moved. Watch `get_screen`
   (`javaFreeMemoryMB`); on a long session `close_replay` and `open_replay` again (the edit is saved at once).
8. **Restart before the big export.** After many rebuilds the game keeps memory and shader state. Before a long or
   final export ask the person to restart the game and reopen the replay, then `get_state`, the checks, `start_export`.
   Never restart it yourself, and never while an export runs.
9. **One change at a time you can undo.** `batch` for a set of related edits, `undo {"steps": n}` for a wrong one. A `batch` is one undo step and
   is not safe to run twice (it adds the actors twice): `scene_state` before repeating. Keep
   the person's own cameras, markers and actors: add yours, named clearly.
10. **Leave the photo scene.** Frames and exports of the film never show it, but the person's screen does until
    `photo_setup {"open": false}` (the scene is kept): call it once the photo is written.
11. **Cameras are cut in.** A camera you add shows in no frame and no export until `edit_cut` puts it on the track,
    and the track needs an end (`edit_cut {"action": "end", "tick": T}`: read `trackEnd` in the answer).

## Known limits

- **Picture sizes.** `render_frame` and `render_frames` draw 640 pixels wide by default, up to 4096 a side (the real
  export size is `render_export_frame`); at most 16 frames and 8 MB a call, the rest in pages. `contact_sheet` cells
  are 120 to 320 pixels wide. Ask for the ratio you export (`405x720` for 9:16). Photos go up to 16384 a side.
- **Soft check frames.** A frame wears the effects of the camera live at that tick; `effects: "none"` draws it clean.
- **Particles.** They spawn only while the replay plays or exports: a paused frame shows none (a sharp `PARTICLE_TEXT`
  is the exception, and reads backwards from behind or above). Set `max_screen` (percent of the frame height) to 4
  to 8 on a burst the camera will be near. A `BEAM` stays on its line with the default speed 0.
- **Speed.** Speed keys go from 0.1 to 8: 0 does not exist. For a stopped picture use a freeze (`edit_speed
  add_freeze`). With `orbit` and `push` the camera turns around its target and
  moves in while the picture holds (bullet time), in the preview and in the export.
- **Encoder.** By default the graphics card encodes when it can. `HEVC` and `AV1` exist only on a card that encodes them:
  elsewhere the file is H.264. `timings` of `get_export` names what was used.
- **Express clip.** While the person makes one, the tools that change the film answer that it is busy: wait, or ask.
- **Lights.** At most 16 are drawn at once, the nearest and brightest.
- **Floating texts.** A replay made on a server often shows its holograms. Look for them on the first frames, and hide them
  for a film unless they are the subject: `set_editor_view {"hideFloatingTexts": true}` (1.4.9, `references/workflow.md`).
- **Emotes.** The legs of an emote do not follow a path (play it standing or accept sliding). Arms through the head
  are corrected by the mod from 1.4.7 on: `references/emotes.md`.
- **Eyebrows.** 3D brows and expressions need the setting "3D eyebrows" (off by default, no tool switches it): ask.
- **Voices** need a media service the person set up (`list_media_services`); without one, subtitles only.
- **Same name, same thing.** Argument names are camelCase; old snake_case names work but are deprecated.

## Limits and safeguards

- **Read only** (`mcp.readOnly`): every change is refused, reads keep working. Say so instead of retrying.
- **Deleting files** (`delete_replay`, `delete_export`, `discard_export`) needs **Allow deleting files**
  (`mcp.allowDestructive`, off by default). Never ask for it unless the person wants files gone.
- **Playing the player's character** (`drive_*`, `live_photo`): off until the person switches on *Let AI assistants
  drive my player* (`drive.allowDriving`). It presses the same keys a person does, at normal speed. It never runs while
  a replay is open. On a multiplayer server that server's rules on bots apply: warn the person and do not drive there
  unless they confirm. They take control back with any key, the mouse, Esc or Backspace. A live photo on a
  multiplayer world stays within 4 blocks of the player.
- Opening a replay is refused while the person is in a world of their own, recording or exporting: ask them.
- `close_replay` goes back to the title screen; do not close a replay the person is working in unless asked.
- Never rewrite the files of a replay by hand (`stream.bin.gz`, `index.bin`). Edit through the tools.
- The server only listens on 127.0.0.1 and needs the token. Never ask for the token, never print it, never switch on
  deleting files or driving the player without a clear yes.
- For first use and settings help: `references/setup.md`; someone who only asks for a film skips the questions.
