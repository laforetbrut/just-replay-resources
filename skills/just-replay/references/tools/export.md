# Export

15 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `start_export`, `export_film`, `get_export`, `get_export_settings`, `render_export_frame`, `cancel_export`, `get_export_queue`, `cancel_queued_export`, `list_exports`, `resume_export`, `delete_export`, `discard_export`, `start_sequence_export`, `get_sequence`, `cancel_sequence`.

### `start_export` (Export a video)

*changes things (refused when `readOnly` is on)*

Starts a video export of the open replay as the export screen does: the project's camera path and cuts with every effect, overlay and sound, into the export folder. The range is the cut track, else the storyboard's shots on their selected takes (when they follow each other in this replay), else the keyframes of the selected camera, unless from and to are given. Settings left out are the player's export settings (which this never changes). The file never overwrites another: a taken name gets _2. The export runs on; get_export follows it, cancel_export stops it. Needs FFmpeg for an MP4.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `from` | integer | 0 to 100000000 | First tick exported. |
| `to` | integer | 1 to 100000000 | Last tick exported. |
| `name` | string |  | File name before the range and the extension; the replay's name when left out. |
| `fps` | integer | 10 to 240 | Frames per second, 10 to 240. |
| `quality` | integer | 0 to 51 | x264 quality factor (CRF), 0 to 51, lower is better (18 is visually lossless). |
| `resolution` | one of `WINDOW`, `HD_720`, `FULL_HD_1080`, `QHD_1440`, `UHD_2160` |  | Size: WINDOW keeps the window's, the others render at that size. |
| `width` | integer | 16 to 7680 | Exact width in pixels, with height (replaces resolution). |
| `height` | integer | 16 to 7680 | Exact height in pixels, with width. |
| `aspect` | string |  | Picture format: SCREEN (the window's shape, or 16:9 at a chosen resolution), WIDE (16:9), VERTICAL (9:16, short vertical videos), SQUARE (1:1), PORTRAIT (4:5), CINEMA (21:9) or FREE (width and height given; a format with a ratio also takes a width and height of its shape); the ratio itself ("9:16") works too. The short side comes from the resolution, or the window. The player's setting when left out. |
| `maxSizeMb` | number | 0 to 100000 | Largest MP4 file in megabytes (10^6 bytes), sound included: the video rate is capped to fit, the sound lowered when the budget is tight. 0 for no limit. Refused when the limit is too small for a watchable picture at this size and length (the answer gives the least size that works). The player's setting when left out. |
| `format` | one of `mp4`, `png`, `wav` | default `"mp4"` | mp4 (default), png for a folder of PNG frames with the sound as a WAV, or wav for the sound alone (the range is still played through for the camera, no picture is written). |
| `rangeInName` | boolean |  | Ends the file name with the range it holds (the player's setting when left out). |
| `settleOnCuts` | boolean |  | After a cut to another camera or a camera jump, the export clock waits until the chunks around the new view are built, so the shot never starts on missing terrain (the player's setting when left out, on by default). The video keeps its exact length. |
| `transparent` | boolean |  | png only: clears the background to transparent (RGBA PNG, straight alpha), for keying without a green screen. The player's setting when left out. |
| `background` | one of `SKY`, `SKY_AND_WORLD` |  | What a transparent export removes: SKY (sky and clouds) or SKY_AND_WORLD (only entities, actors and what they hold stay). |
| `motionBlur` | number | 0 to 1 | Motion blur: fraction of a frame the shutter stays open, 0 (off) to 1; 0.5 is the film look. The player's setting when left out. |
| `blurSamples` | integer | 2 to 16 | Sub-frames rendered and averaged per frame with motion blur, 2 to 16. |
| `keepLiveSound` | boolean |  | The sounds playing in the game when the export starts go on instead of being stopped (music of other mods). Only what the player hears: the video's sound is built from the replay either way. The player's setting when left out, off by default. |
| `extractFades` | boolean |  | For a range that is only part of the film: true fades in and out at the ends of the range, false keeps the project's fades where the film starts and ends, so the video is exactly that part of the film. The player's setting when left out, true by default. |
| `reuseParts` | boolean |  | mp4 only: parts of an earlier export of the same range and settings whose shots did not change are taken instead of rendered again (exports longer than resumeSeconds, in parts of that length); the parts of this one are kept for the next. get_export gives partsReused. The player's setting when left out, off by default. |
| `encoder` | one of `AUTOMATIC`, `GRAPHICS_CARD`, `PROCESSOR` |  | mp4 only: AUTOMATIC encodes on the graphics card when one of its encoders works, else with a fast x264; GRAPHICS_CARD does the same and tells the player when none works; PROCESSOR is x264 at its usual pace, slower with smaller files. A size limit always uses the processor. The timings of get_export name the encoder used. The player's setting when left out. |
| `videoFormat` | one of `H264`, `HEVC`, `AV1` |  | mp4 only: H264 plays everywhere; HEVC and AV1 write smaller files, only on a graphics card that encodes them. Where the card cannot, with a size limit, with the encoder PROCESSOR or for a preview, the video is in H264: the timings of get_export tell which was written. The player's setting when left out. |
| `preview` | boolean | default `false` | mp4 only: a quick preview to check the film before the real export. The same film and sound, at most 720 pixels on its short side and 30 frames a second, encoded as fast as this computer can, without motion blur or size limit; its name ends with _preview and a crash loses it. The player's settings do not change. |
| `loudness` | number | -30 to -9 | Integrated loudness of the sound in LUFS, -30 to -9 (-14 for most video sites), for this export only; the project's target (set_audio_mix loudness, the Sound tab) when left out. |
| `stems` | boolean | default `false` | Also writes the voices (voice chat and voice tracks), the sound effects (game sounds and tracks of sound effects only) and the music (the other tracks) as WAVs beside the file: <name>.voices.wav, <name>.effects.wav, <name>.music.wav (audio.<stem>.wav inside a PNG folder), as long as the film, at its loudness gain. Off by default. |
| `queue` | boolean | default `false` | Puts the export at the end of the export queue instead of starting it now: it starts once the exports before it are done, while this replay is open. get_export_queue follows it, cancel_queued_export takes it back. |

### `export_film` (Export the film)

*changes things (refused when `readOnly` is on)*

Exports every shot on its selected take, in storyboard order, joined with their transitions into one MP4 (a sequence export: follow it with get_sequence, stop it with cancel_sequence). With aspects, one film per format: the first starts now, the others wait in the export queue (get_export_queue), each file named after its format (film_16x9, film_9x16).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `name` | string |  | File name (default: film). |
| `resolution` | one of `WINDOW`, `HD_720`, `FULL_HD_1080`, `QHD_1440`, `UHD_2160` |  | Size (the export settings when left out). |
| `aspect` | string |  | Picture format: WIDE (16:9), VERTICAL (9:16), SQUARE (1:1), PORTRAIT (4:5), CINEMA (21:9) or SCREEN, or the ratio itself ("9:16"). The export settings when left out. |
| `aspects` | array of string | 0 to 6 items | Several picture formats, one film each, e.g. ["16:9", "9:16"]. |
| `loudness` | number | -30 to -9 | Integrated loudness of the sound in LUFS, -30 to -9 (-14 for most video sites), for this export only; the project's target (set_audio_mix loudness, the Sound tab) when left out. |
| `fps` | integer | 10 to 240 | Frames per second. |
| `crf` | integer | 0 to 51 | Quality, 0 best to 51 worst. |

### `get_export` (Export progress)

*reads only*

How the video export goes: running or not, file, range, frames written of how many, percent, time spent and left, and how the last export ended (written, failed or cancelled). After the last frame (active false, percent 100) the export is still finishing: parts are joined and the sound added. Only done true means the file is complete; soundMissing tells it was written without its sound. With 'wait' the answer comes once the export is done or the wait ran out. Also gives the file's width and height, its size so far (bytes) and, under a size limit, the limit and the video rate cap. timings says where the time goes, in milliseconds: warm-up, chunks after cuts, game and picture, read back, waiting for the encoder, last frames, sound, file, check, and the slowest of them.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `wait` | boolean | default `false` | Answer once the export is done (or the wait ran out) instead of at once. |
| `waitSeconds` | integer | 1 to 25, default `25` | Longest wait with 'wait', in seconds. |

### `get_export_settings` (Export settings)

*reads only*

The player's export settings as the export screen leaves them (format, size, frame rate, quality, size limit, transparency, motion blur...), the size of the file they give in this window, and the size each picture format would give. Changes nothing: start_export takes any of them as arguments for one export.

No arguments.

### `render_export_frame` (Render a frame at export size)

*changes things (refused when `readOnly` is on)*

Draws the frame of a tick the way the video export does, at the file's final size (the player's export settings, or the format and size given), and saves it as a PNG in the export folder: any width and height from 16 to 7680 pixels and 33177600 pixels in all (7680x4320), 1080x1920 or 2560x1440 as well as the named resolutions. Returns the file's name and path, its size, and a smaller JPEG copy to look at.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `tick` | integer | 0 to 100000000 | Tick to look at (20 per second). The play head when left out, seen as it stands; another tick is reached by jumping there and back, unseen by the player. A jump out of time stops, the replay paused, and the call fails saying where. |
| `aspect` | string |  | Picture format: SCREEN (the window's shape, or 16:9 at a chosen resolution), WIDE (16:9), VERTICAL (9:16, short vertical videos), SQUARE (1:1), PORTRAIT (4:5), CINEMA (21:9) or FREE (width and height given; a format with a ratio also takes a width and height of its shape); the ratio itself ("9:16") works too. The short side comes from the resolution, or the window. |
| `resolution` | one of `WINDOW`, `HD_720`, `FULL_HD_1080`, `QHD_1440`, `UHD_2160` |  | Size as in start_export. |
| `width` | integer | 16 to 7680 | Exact width in pixels, with height. |
| `height` | integer | 16 to 7680 | Exact height in pixels, with width. |
| `name` | string |  | File name before _frame_<tick>.png; the replay's name when left out. |
| `previewWidth` | integer | 64 to 1280, default `640` | Width of the JPEG copy returned (the height follows). |

### `cancel_export` (Cancel the export)

*changes things (refused when `readOnly` is on)*

Stops the running video export, as Escape does (a sequence export stops as a whole, as cancel_sequence does); its unfinished files (video, parts, subtitles, log) are removed and the replay goes back to where it was. get_export then says cancelled.

No arguments.

### `get_export_queue` (Export queue)

*reads only*

The exports waiting in the export queue, in the order they run (one at a time): id, video or sequence, name, replay, range, state (WAITING, RUNNING, DONE, FAILED, CANCELLED, INTERRUPTED), percent of the running one, and the file written or why it failed. After a restart the queue comes back paused: the player resumes it from the export screen. A video waits until its replay is open.

No arguments.

### `cancel_queued_export` (Cancel a queued export)

*changes things (refused when `readOnly` is on)*

Takes a waiting export out of the queue (it is marked cancelled), or stops the queued export running now as cancel_export does, its unfinished files removed.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `id` | integer | required, 1 to 2147483647 | Id of the export in get_export_queue. |

### `list_exports` (Exported videos)

*reads only*

The files of the export folder, newest first: videos, PNG frame folders, stills and sounds, with their size and date; then the exports a crash interrupted (interrupted), which resume_export goes on with and discard_export throws away.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `limit` | integer | 1 to 500, default `50` | Most files given. |
| `offset` | integer | 0 to 1000000, default `0` | Files skipped first. |

### `resume_export` (Resume an interrupted export)

*changes things (refused when `readOnly` is on)*

Goes on with an export a crash interrupted (list_exports gives them under interrupted): opens its replay when needed and renders from its last resume point, with the settings it started with; the parts are joined and the sound added at the end. Refused when the replay or the project changed since. get_export follows it.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `file` | string | required | File name of the interrupted export, as list_exports gives it under interrupted. |

### `delete_export` (Delete an exported file)

*deletes files (needs `allowDestructive`)*

Deletes an exported video, PNG frame folder or still for good. Refused unless the player switched on 'Allow deleting files' in the MCP settings, and for the export running now. There is no undo.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `file` | string | required | Name of the file or folder, as list_exports gives it. |

### `discard_export` (Discard an interrupted export)

*deletes files (needs `allowDestructive`)*

Throws an interrupted export away for good: its parts folder and, for a PNG sequence, the frames written so far. Refused unless the player switched on 'Allow deleting files' in the MCP settings. There is no undo.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `file` | string | required | File name of the interrupted export, as list_exports gives it under interrupted. |

### `start_sequence_export` (Export a sequence of replays)

*changes things (refused when `readOnly` is on)*

Exports several replays (or ranges of one) one after the other with the same settings, each with its own edit (cameras, cuts, effects), then joins them into one MP4 with a transition between parts. With music, that file is the only sound (from musicStart in the file, musicOffset into the video, at musicVolume, faded out over the last musicFadeOut seconds); without, each part keeps its game sound, crossfaded on transitions. Opens each replay in turn (the replay open now when 'replay' is left out or 'current'). The part files are deleted unless keepParts. Runs on; get_sequence follows it, cancel_sequence stops it. Needs FFmpeg.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `parts` | array of object | required, 1 to 32 items | The parts in order: {replay (folder name, or 'current'), from, to (replay ticks; left out: the project's export range, else the whole replay), transition (into the next part: none, fade, fadeblack, fadewhite, wipeleft, wiperight, slideleft, slideright, circleopen, dissolve, zoomin), transitionSeconds (default 1)}. |
| `parts[].replay` | string |  | Folder name of the replay, or 'current'. |
| `parts[].from` | integer | 0 to 100000000 | First tick. |
| `parts[].to` | integer | 1 to 100000000 | Last tick. |
| `parts[].transition` | one of `none`, `fade`, `fadeblack`, `fadewhite`, `wipeleft`, `wiperight`, `slideleft`, `slideright`, `circleopen`, `dissolve`, `zoomin` | default `"none"` | Transition into the next part. |
| `parts[].transitionSeconds` | number | 0.05 to 10 | Length of the transition. |
| `name` | string |  | File name of the result (sequence by default); a taken name gets _2. |
| `music` | string |  | Music file of the audio folder (any format FFmpeg reads), the only sound of the result. |
| `musicOffset` | number | 0 to 36000 | Seconds into the video where the music starts. |
| `musicStart` | number | 0 to 36000 | Seconds into the music file where it starts. |
| `musicVolume` | number | 0 to 4 | Volume of the music, 0 to 4 (1 = as is). |
| `musicFadeOut` | number | 0 to 60 | Fade out at the end of the video, in seconds. |
| `keepParts` | boolean |  | Keep the part files beside the result (default false). |
| `gameAudio` | boolean |  | Without music: keep the game sound of the parts (default true). |
| `fps` | integer | 10 to 240 | Frames per second, 10 to 240 (the export settings when left out). |
| `quality` | integer | 0 to 51 | x264 quality factor (CRF), 0 to 51 (the export settings when left out). |
| `resolution` | one of `WINDOW`, `HD_720`, `FULL_HD_1080`, `QHD_1440`, `UHD_2160` |  | Size of every part (the export settings when left out). |
| `width` | integer | 16 to 7680 | Exact width, with height (even). |
| `height` | integer | 16 to 7680 | Exact height, with width (even). |

### `get_sequence` (Sequence progress)

*reads only*

How the sequence export goes: the part being exported of how many, its progress and the overall one, then the join, and how it ended (written with its file and length, failed with why, or cancelled).

No arguments.

### `cancel_sequence` (Cancel the sequence)

*changes things (refused when `readOnly` is on)*

Stops the running sequence export: the part being exported is cancelled and the part files are removed.

No arguments.
