# Sound, voices, music and subtitles

8 tools. Generated from the mod's code: do not edit by hand.

Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.

Tools here: `edit_audio_track`, `edit_audio_clip`, `set_audio_mix`, `detect_beats`, `list_media_services`, `generate_media`, `edit_subtitle`, `import_script`.

### `edit_audio_track` (Edit an audio track)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes an audio track of the edit (music and sound design mixed over the game sounds). Removing a track removes its clips; the audio files stay.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove` | required | add, update or remove. |
| `track` | string |  | update, remove: id or exact name of the track. |
| `name` | string |  | Name of the track. |
| `volume` | number | 0 to 4 | Volume of the track, 0 to 4 (1 leaves the clips as they are). |
| `mute` | boolean |  | Silences the track. |
| `solo` | boolean |  | Plays only the solo tracks. |
| `crossfade` | boolean |  | Overlapping clips crossfade instead of adding up. |
| `voice` | boolean |  | Holds voices: the music goes down under it when duckMusic is on. |
| `followSpeed` | boolean |  | In videos under a speed track (edit_speed, add_freeze): true, the clips follow the picture, stretched and lower in a slow motion and paused on a freeze; false (the default), they play on in real time from where the picture reaches them, as music does. |
| `duck` | number | -1 to 1 | How much this track goes down while a voice (voice chat, voice track) is heard, 0 to 1, even with duckMusic off; negative to take the project's duckMusicAmount again. |

### `edit_audio_clip` (Edit an audio clip)

*changes things (refused when `readOnly` is on)*

Adds, changes, moves to another track or removes a clip of an audio file (list_files kind=audio) on a track. A clip starts at a timeline tick ('start', the play head for a new one) and plays its file from 'in' to 'out' (source ticks, the whole file by default), at a volume with fades, a speed and an optional loop. A new clip goes on 'track', else the first track (made when there is none). A clip is heard the same everywhere (anchor GLOBAL), or from a point (POSITION) or an entity it follows (ENTITY): louder near the camera, silent past 'range', panned to the side of the picture it is on, in the preview and the videos. The file is decoded first, which takes a moment for a long one.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `move`, `remove` | required | add, update, move or remove. |
| `clip` | string |  | update, move, remove: id of the clip. |
| `track` | string |  | add: the track it goes on. move: the track it moves to. Id or exact name. |
| `file` | string |  | add: a file of the audio folder (list_files kind=audio), or a Minecraft sound effect 'sound:<sound event id>' such as sound:minecraft:entity.creeper.primed (speed = pitch). |
| `anchor` | one of `GLOBAL`, `POSITION`, `ENTITY` |  | Where it is heard from: GLOBAL (everywhere the same, the default), POSITION ('position') or ENTITY ('entity'). |
| `position` | array of number | 3 to 3 items | POSITION: the point [x, y, z] it is heard from. |
| `entity` | string |  | ENTITY: the entity it follows (list_entities gives the ids), actor:<id>, or recorder. A recorded entity must be in the replay at the clip's start. |
| `range` | number | 1 to 512 | POSITION, ENTITY: distance in blocks at which it fades to silence, 1 to 512 (16 by default). |
| `spatial` | number | 0 to 1 | POSITION, ENTITY: share placed against the camera, 0 (heard as a global clip) to 1 (the default). |
| `start` | integer | 0 to 100000000 | Timeline tick where the clip starts (the play head for a new clip). |
| `startMillis` | integer | 0 to 49 | Milliseconds after 'start' where the clip begins, 0 to 49 (a tick lasts 50 ms): places a sound between two ticks. |
| `in` | number | 0 to 100000000 | First source tick played (trim). |
| `out` | number | 0 to 100000000 | Source tick where it stops, or wraps when looping (the end of the file for a new clip). |
| `volume` | number | 0 to 4 | Volume, 0 to 4. |
| `fadeIn` | integer | 0 to 100000000 | Fade in, in ticks from the start of the clip. |
| `fadeOut` | integer | 0 to 100000000 | Fade out, in ticks before the end of the clip. |
| `fadeCurve` | one of `LINEAR`, `EQUAL_POWER`, `EXPONENTIAL` |  | Shape of both fades: LINEAR, EQUAL_POWER or EXPONENTIAL. |
| `loop` | boolean |  | Repeats the trimmed part for 'length' ticks. |
| `length` | integer | 1 to 100000000 | Looping clips: length on the timeline, in ticks. |
| `offset` | number | 0 to 100000000 | Looping clips: source position at the start of the clip, in ticks after 'in'. |
| `speed` | number | 0.5 to 2 | Playback rate, 0.5 to 2; the pitch follows. |

### `set_audio_mix` (Set the sound mix)

*changes things (refused when `readOnly` is on)*

Sets the mix of the recorded sounds under the audio tracks: their volume, the volume of each kind of game sound (footsteps, players, blocks, hostile, neutral, ambient, weather, records), muting them, the recorded voice chat, ducking (game sounds and voices lowered while a clip plays), the music lowered under the voices (voice chat and voice tracks) and the loudness target of the exported sound.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `gameVolume` | number | 0 to 1 | Volume of the recorded game sounds, 0 to 1. |
| `soundGains` | object |  | Volume of kinds of game sounds, 0 to 4, such as {"footsteps": 0.5}; null for the default of a kind. |
| `muteGame` | boolean |  | Silences the recorded game sounds (the voices keep their own switch). |
| `voices` | boolean |  | Plays the recorded voice chat and puts it in the videos. |
| `ducking` | boolean |  | Lowers the game sounds and voices while an audio clip plays. |
| `duckAmount` | number | 0 to 1 | How much ducking lowers them, 0 to 1. |
| `duckMusic` | boolean |  | Lowers the tracks not marked as voice while the voice chat or a voice track is heard. |
| `duckMusicAmount` | number | 0 to 1 | How much the music goes down under the voices, 0 to 1. |
| `loudnessTarget` | boolean |  | Brings the exported sound to the loudness target (applied at export only); switched on without loudness, the target is -14 LUFS. |
| `loudness` | number | -30 to -9 | Loudness target of the exported sound in LUFS, -30 to -9; switches the target on. |

### `detect_beats` (Detect the beats of music)

*changes things (refused when `readOnly` is on)*

Finds the tempo (BPM), the beats and the bars (4/4) of an audio clip of the open replay, or of a file of the audio folder. For a clip, the beats are kept on it as a beat grid (saved in project.json, drawn on the timeline, used by snap=beat|bar of edit_cut and edit_camera_keyframe) and given as replay ticks, following the clip's start, trim, speed and loop. For a file, they are ticks from the start of the file (20 per second). Decoding and analysis take a few seconds for a song.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `clip` | string |  | Id of an audio clip of the open replay (get_project section=audio gives them). |
| `file` | string |  | Name of a file of the audio folder (list_files kind=audio), instead of a clip. |
| `store` | boolean | default `true` | Clip: keep the beat grid on the clip (default true). |
| `limit` | integer | 1 to 2000, default `500` | Beats listed at most (all are stored). |

### `list_media_services` (List media services)

*reads only*

The media services the player set up in the settings (Media services...): name, what each can make (VOICE, EFFECT, MUSIC, VOICE_CHANGE, IMAGE), its template (ELEVENLABS or HTTP), the host it is sent to, whether a key is saved and the default voice. Keys are never shown. Empty when none is set up: only the player can add one.

No arguments.

### `generate_media` (Generate a medium)

*changes things (refused when `readOnly` is on)*

Asks a media service of list_media_services for a voice (text to speech), a sound effect, music, a voice change of an audio clip or a picture, saves the file in the audio or images folder and puts it in the project as one undo step. Audio goes on 'track' (else the first, made when there is none) at 'start' (the play head by default); with 'actor' it is heard from that actor (3D sound). A picture goes into the IMAGE overlay 'overlay'. The clip or overlay keeps the prompt and service, so the player can regenerate it. Paid services use the player's credits: generate what the scene needs, once. Takes up to 180 s. Several lines: one batch of generate_media calls.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `service` | string | required | Name of the service, as list_media_services gives it. |
| `kind` | one of `VOICE`, `EFFECT`, `MUSIC`, `VOICE_CHANGE`, `IMAGE` |  | What to make; the service's only kind by default. |
| `prompt` | string |  | VOICE: the text spoken. EFFECT, MUSIC, IMAGE: what it should sound or look like. |
| `seconds` | number | 0 to 600 | EFFECT, MUSIC: wanted length, 0 lets the service choose (EFFECT 0.5 to 30.0, MUSIC 3.0 to 600.0). |
| `voice` | string |  | VOICE, VOICE_CHANGE: voice id of the service; the service's default voice when absent. |
| `source` | string |  | VOICE_CHANGE: the file of the audio folder spoken again (list_files kind=audio). |
| `track` | string |  | Audio: the track it goes on, id or exact name. |
| `start` | integer | 0 to 100000000 | Audio: timeline tick of the clip (the play head by default). |
| `actor` | string |  | Audio: actor id or name the clip is heard from. |
| `overlay` | string |  | IMAGE: id or name of the IMAGE overlay that shows the picture. |

### `edit_subtitle` (Edit the subtitles)

*changes things (refused when `readOnly` is on)*

Adds, changes or removes a subtitle (index from get_project, in start order), clear removes them all; 'burnIn' draws them on the frames, 'safeArea' wraps and keeps them inside the safe zones of each export format, 'srt' writes an .srt next to each exported video (a film gets one for the film).

| Argument | Type | Limits | Description |
|---|---|---|---|
| `action` | one of `add`, `update`, `remove`, `clear`, `options` | required | add, update, remove, clear or options. |
| `index` | integer | 0 to 100000 | update, remove: index of the subtitle. |
| `burnIn` | boolean |  | options: draw the subtitles on the frames. |
| `safeArea` | boolean |  | options: keep the drawn subtitles inside the safe zones of the frame. |
| `srt` | boolean |  | options: write an .srt next to exported videos. |
| `text` | string |  | Text; \n starts a new line. |
| `start` | integer | 0 to 1073741823 | First tick shown. |
| `end` | integer | 1 to 1073741823 | Tick after the last one shown. |
| `color` | string |  | Text colour #RRGGBB. |
| `size` | number | 0.02 to 0.2 | Line height as a share of the frame height, 0.02 to 0.2. |
| `position` | one of `BOTTOM`, `TOP` |  | BOTTOM or TOP; drops a point given by x and y. |
| `x` | number | -0.5 to 1.5 | Centre of the text across the frame, 0 left to 1 right (placed by hand: position is then ignored). |
| `y` | number | -0.5 to 1.5 | Centre of the text down the frame, 0 top to 1 bottom. |
| `background` | boolean |  | A dark plate behind the text. |

### `import_script` (Import a script)

*changes things (refused when `readOnly` is on)*

Lays a film script on the timeline from 'start' (the cursor when left out): 'Name: line' becomes a subtitle and a clip on the Dialogue track placed on the actor of that name (silent, or 'Name: line {file}' with a file of the audio folder), '[shot name]' a marker, '(Name: action seconds)' an actor action (wave, point, sit...), any other '(...)' a marker note; '#' starts a comment. Lines follow each other, each lasting its reading time. Answers what was placed and the speakers no actor is named after.

| Argument | Type | Limits | Description |
|---|---|---|---|
| `script` | string | required | The script, one entry a line. |
| `start` | integer | 0 to 1073741823 | First tick. |
