# Just Replay settings

Generated from the mod's code: do not edit by hand.
Every client setting, section by section, as the file `config/justreplay-client.json` (in the game folder) holds them. Each
one gives its category and name on the settings screen (English, French), its key in the file, its default and
limits, what it does (the comment the file carries) and when a change takes effect.

The settings screen opens from the gear button of the replay list and of the replay editor, and on Forge
and NeoForge from the Mods list (Just Replay, Config). Its search field finds a setting by its name or by what
it does, in English and in French. Its Done button saves. The file is JSON with `//`
comment lines; deleting a line puts its default back. Edit it only while the game is closed.

## Contents

- [Recording](#recording) (`recording`)
- [Playback](#playback) (`playback`)
- [Video export](#export) (`export`)
- [Editor](#editor) (`editor`)
- [Live photo](#livephoto) (`livePhoto`)
- [MCP server (AI assistants)](#mcp) (`mcp`)
- [Full timeline](#timeline) (`timeline`)
- [Workspaces](#workspaces) (`workspaces`)
- [AI driving](#drive) (`drive`)
- [Mod integrations](#compat) (`compat`)

## recording

**Recording** / **Enregistrement**. Recording.

| Key | On screen (EN / FR) | Type | Default | Limits or choices | Takes effect | What it does |
|---|---|---|---|---|---|---|
| `autoRecordMultiplayer` | Recording: Auto record on servers / Enregistrement : Enregistrement auto sur les serveurs | true or false | `false` |  | next recording or instant replay buffer | Start recording automatically when joining a server. |
| `autoRecordSingleplayer` | Recording: Auto record in singleplayer / Enregistrement : Enregistrement auto en solo | true or false | `false` |  | next recording or instant replay buffer | Start recording automatically when opening a singleplayer world. |
| `recordingSign` | On screen: REC sign while recording / À l'écran : Logo REC pendant l'enregistrement | one of | `SHOWN` | `SHOWN` (Shown / Affiché), `DISCREET` (Red dot / Point rouge), `HIDDEN` (Hidden / Masqué) | at once | The REC sign while recording: SHOWN (with the time), DISCREET (a small red dot) or HIDDEN. The recording goes on either way, the pause menu says for how long, and your videos never show the sign. |
| `recordingSignCorner` | On screen: Corner of the REC sign / À l'écran : Coin du logo REC | one of | `TOP_LEFT` | `TOP_LEFT` (Top left / Haut gauche), `TOP_RIGHT` (Top right / Haut droite), `BOTTOM_LEFT` (Bottom left / Bas gauche), `BOTTOM_RIGHT` (Bottom right / Bas droite) | at once | Corner of the screen the REC sign shows in. |
| `recordingSignTold` | not on the screen | true or false | `false` |  | at once | The first recording showed the note that says how to hide the REC sign. |
| `captureExtraChunks` | Advanced: Record cached chunks / Avancé : Enregistrer les chunks en cache | true or false | `true` |  | next recording or instant replay buffer | Also record the chunks the client has beyond the server view distance (cached chunks of mods such as Bobby), a few per tick, so replays show the whole render distance. |
| `captureVoiceChat` | Recording: Record voice chat / Enregistrement : Enregistrer le chat vocal | true or false | `true` |  | at once | Record Simple Voice Chat audio (other players and your microphone) when that mod is installed. |
| `recordViewDistance` | Recording: Recorded view distance (chunks) / Enregistrement : Distance enregistrée (chunks) | whole number | `0` | 0 to 64 | next recording or instant replay buffer | Chunks around the player asked to the server while recording, so a camera far from the player still finds terrain. The game keeps drawing its own render distance. A server sends at most its own view distance, the game itself at most 32. About 9 KB on disk per chunk: 18 MB for 24 chunks around a still player, 31 MB for 32, and 0.4 MB more every 16 blocks travelled. Singleplayer also generates that terrain. 0 asks for nothing more. |
| `extraChunkRadius` | Advanced: Cached chunk radius / Avancé : Rayon des chunks en cache | whole number | `32` | 2 to 64 | next recording or instant replay buffer | Largest radius (in chunks around the player) of the cached chunks and checkpoints recorded beyond the server view distance. Each chunk is written once per recording; a larger radius means more data on disk. |
| `checkpointMinutes` | Advanced: Minutes between checkpoints / Avancé : Minutes entre les points de reprise | whole number | `5` | 1 to 30 | at once | Minutes between two checkpoints of a recording (snapshots that make seeking fast). Fewer checkpoints means fewer bytes written; recordings shorter than this have none. |
| `replayBuffer` | Recording: Instant replay buffer / Enregistrement : Tampon du replay instantané | true or false | `false` |  | at once | Instant replay: always keep the last minutes of play in memory (compressed), from joining a world or server, so the 'Save last minutes' key can save them as a replay after the fact. |
| `bufferMinutes` | Recording: Instant replay length (minutes) / Enregistrement : Durée du replay instantané (minutes) | whole number | `5` | 1 to 120 | at once | Minutes kept by the instant replay buffer (1 to 120). Saved clips start at the last checkpoint before that window, so they can be up to a minute longer (a fifth longer for long windows). WARNING: the buffer lives in RAM. Expect roughly 10 to 25 MB per 10 minutes on a busy server, more with cached chunks: about 150 to 300 MB for 2 hours. Lower it if your game is short on memory. |
| `nextMinutes` | Recording: Timed recording length (minutes) / Enregistrement : Durée de l'enregistrement minuté (minutes) | whole number | `5` | 1 to 240 | next recording or instant replay buffer | Length of a recording started with the 'Record next minutes' key; it stops by itself. |
| `nameOnSave` | Recording: Ask for a name when saving / Enregistrement : Demander un nom à la sauvegarde | true or false | `true` |  | next save of a replay | Ask for a name when a recording stops or the last minutes are saved. The replay is saved under the date and time first; Esc or Skip keeps that name. |
| `highlights` | Recording: Find the highlights / Enregistrement : Trouver les moments forts | true or false | `true` |  | next save of a replay | Look for the highlights of a recording once it is saved (deaths, bosses, advancements, explosions, falls, fights) and put the best ones on its timeline as markers. |

## playback

**Playback** / **Lecture**. Watching replays.

| Key | On screen (EN / FR) | Type | Default | Limits or choices | Takes effect | What it does |
|---|---|---|---|---|---|---|
| `seekStepSeconds` | Replays: Seek step (seconds) / Replays : Pas de saut (secondes) | whole number | `5` | 1 to 600 | at once | Seconds skipped by the seek keys. |
| `cleanHud` | On screen: Hide HUDs in replays / À l'écran : Masquer les HUD dans les replays | true or false | `true` |  | at once | Hide the hotbar, health, crosshair and every HUD added by other mods while watching a replay. Chat, titles, boss bars, scoreboard and the tab list stay visible since they are part of the recording. |
| `hidePlayerArmor` | Replays: Hide player armor in replays / Replays : Masquer l'armure des joueurs dans les replays | true or false | `false` |  | at once | Hide the armor of every player (helmet, chestplate, leggings, boots, elytra) while watching a replay and in exported videos. The editor can also hide it on one player or one actor. |
| `viewDistance` | Replays: Replay view distance (chunks) / Replays : Distance d'affichage du replay (chunks) | whole number | `32` | 8 to 96 | next replay opened | Chunks kept around the camera while watching a replay. Chunks the recording server unloaded stay visible up to this distance instead of disappearing. |
| `renderDistance` | Replays: Smallest replay render distance / Replays : Distance d'affichage minimale | whole number | `0` | 0 to 64 | next replay opened | Smallest render distance (in chunks) of replays and exported videos, whatever the game's own option; only recorded chunks show. The fast preview of the editor stays short. 0 keeps the game's option. |
| `warnModChanges` | Replays: Warn when mods changed / Replays : Prévenir quand des mods ont changé | true or false | `true` |  | next replay opened | Before opening a replay, list the mods that are missing, were added or changed version since it was recorded, with a choice to open it anyway. A replay without a mod list opens directly. |
| `serverResourcePacks` | Replays: Server resource packs / Replays : Packs de ressources du serveur | one of | `CACHED` | `CACHED` (Cached / En cache), `DOWNLOAD` (Download / Télécharger), `OFF` (Off / Désactivé) | at once | Resource packs the recorded server sent (textures, models, sounds). CACHED applies the ones found in the game's cache of server packs, which holds the packs downloaded while playing there; DOWNLOAD also downloads the missing ones from the server's address; OFF never applies them. They are removed when the replay closes. |
| `distantHorizonsLods` | Other mods: Distant Horizons LODs in replays / Autres mods : LOD de Distant Horizons dans les replays | true or false | `true` |  | next replay opened | With Distant Horizons installed, show the distant terrain (LODs) of the recorded world in replays and exported videos. The recorded world's LOD database is copied to a temporary folder when the replay opens and read from there, so the original is never opened or changed; the copy is deleted when the replay closes. Needs a recording made with this option's support (older recordings play without LODs). |
| `distantHorizonsMaxCopyMb` | Advanced: Largest Distant Horizons database copied (MB) / Avancé : Plus grosse base Distant Horizons copiée (Mo) | whole number | `4096` | 16 to 1048576 | next replay opened | Largest Distant Horizons database (in MB, per dimension) copied for a replay. A larger one is skipped and that dimension plays without LODs, to spare the drive. |
| `distantHorizonsFillHoles` | Advanced: Distant Horizons LODs near the camera / Avancé : LOD de Distant Horizons près de la caméra | true or false | `true` |  | next replay opened | With Distant Horizons, show LODs close to the camera too, where the replay has no chunks (a camera far from the recorded player sees holes inside the vanilla render distance otherwise). Turns DH's overdraw prevention down during replays; your DH setting comes back when the replay closes. |
| `distantHorizonsHoldLods` | Advanced: Hold Distant Horizons detail per shot / Avancé : Figer le détail Distant Horizons par plan | true or false | `true` |  | at once | With Distant Horizons, keep the LOD detail fixed for each camera shot: DH centres its detail on the middle of the shot instead of the moving camera, so no LOD swaps or reloads during a travelling shot. |
| `distantHorizonsBlend` | Advanced: Smooth Distant Horizons fade / Avancé : Fondu Distant Horizons adouci | true or false | `true` |  | next replay opened | With Distant Horizons, use DH's smoothest fade between real chunks and LODs during replays (vanilla fade on both passes, dithered LOD fade). Never written to DH's config. |
| `distantHorizonsExportWait` | Advanced: Wait for Distant Horizons LODs (seconds) / Avancé : Attente des LOD Distant Horizons (secondes) | whole number | `30` | 0 to 600 | next export (and the export screen's defaults) | With Distant Horizons, longest wait (in seconds) for the LODs of a shot before an export captures its first frame, and after each cut. 0 never waits. |

## export

**Video export** / **Export vidéo**. Video export.

| Key | On screen (EN / FR) | Type | Default | Limits or choices | Takes effect | What it does |
|---|---|---|---|---|---|---|
| `ffmpegPath` | Advanced: FFmpeg executable / Avancé : Exécutable FFmpeg | text | `"ffmpeg"` |  | next export (and the export screen's defaults) | Path to the ffmpeg executable, or just 'ffmpeg' when it is on the PATH. |
| `fps` | Video export: Frames per second / Export vidéo : Images par seconde | whole number | `60` | 10 to 240 | next export (and the export screen's defaults) | Frames per second of exported videos. |
| `crf` | Video export: Quality (CRF, lower is better) / Export vidéo : Qualité (CRF, plus bas = mieux) | whole number | `18` | 0 to 51 | next export (and the export screen's defaults) | x264 quality factor, lower is better (18 is visually lossless). |
| `encoder` | Video export: Video encoder / Export vidéo : Encodeur vidéo | one of | `AUTOMATIC` | `AUTOMATIC` (Automatic / Automatique), `GRAPHICS_CARD` (Graphics card / Carte graphique), `PROCESSOR` (Processor / Processeur) | next export (and the export screen's defaults) | What encodes the videos. AUTOMATIC uses the encoder of the graphics card when it works, else a fast x264; GRAPHICS_CARD does the same and tells you when none works; PROCESSOR is x264 at its usual pace, slower with the smallest files. An export with a size limit always uses the processor. |
| `videoFormat` | Video export: Video compression / Export vidéo : Compression vidéo | one of | `H264` | `H264` (H.264 / H.264), `HEVC` (HEVC / HEVC), `AV1` (AV1 / AV1) | next export (and the export screen's defaults) | How the videos are compressed. H264 plays everywhere; HEVC and AV1 write smaller files, only on a graphics card that encodes them: anywhere else the video is in H264. |
| `warmupFrames` | Advanced: Warm-up frames / Avancé : Images de préchauffage | whole number | `90` | 0 to 2000 | next export (and the export screen's defaults) | With a shader pack on, the minimum frames rendered before capture starts; capture always waits for the chunks to be built, and without a pack starts as soon as they are. |
| `resumeSeconds` | Advanced: Resume point every (seconds) / Avancé : Point de reprise toutes les (secondes) | whole number | `10` | 0 to 600 | next export (and the export screen's defaults) | Seconds of video per resume point: a longer export is written in parts of this length, so a crash only loses the part being written and the export can be resumed on the next launch. 0 turns it off. |
| `resolution` | Video export: Resolution / Export vidéo : Résolution | one of | `WINDOW` | `WINDOW` (Window / Fenêtre), `HD_720` (720p / 720p), `FULL_HD_1080` (1080p / 1080p), `QHD_1440` (1440p / 1440p), `UHD_2160` (2160p / 2160p) | next export (and the export screen's defaults) | Size of exported videos. WINDOW keeps the window size; the others render at that size whatever the window, or are scaled by FFmpeg when the graphics card cannot render that large. |
| `aspect` | Video export: Export format / Export vidéo : Format d'export | one of | `SCREEN` | `SCREEN` (Screen / Écran), `WIDE` (16:9 wide / 16:9 large), `VERTICAL` (9:16 vertical / 9:16 vertical), `SQUARE` (1:1 square / 1:1 carré), `PORTRAIT` (4:5 portrait / 4:5 portrait), `CINEMA` (21:9 cinema / 21:9 cinéma), `FREE` (Free / Libre) | next export (and the export screen's defaults) | Picture format of exports. SCREEN keeps the sizes above; WIDE (16:9), VERTICAL (9:16), SQUARE (1:1), PORTRAIT (4:5) and CINEMA (21:9) take their short side from the resolution; FREE uses width and height. |
| `freeWidth` | Video export: Free width / Export vidéo : Largeur libre | whole number | `1920` | 16 to 7680 | next export (and the export screen's defaults) | Width of exports in the FREE format (rounded down to an even number). |
| `freeHeight` | Video export: Free height / Export vidéo : Hauteur libre | whole number | `1080` | 16 to 7680 | next export (and the export screen's defaults) | Height of exports in the FREE format (rounded down to an even number). |
| `maxSizeMb` | Video export: Max file size (MB) / Export vidéo : Taille max du fichier (Mo) | number | `0.0` | 0.0 to 100000.0 | next export (and the export screen's defaults) | Largest MP4 file in megabytes, sound included: the video rate is capped to fit. 0 = no limit. An export is refused when the limit is too small for a watchable picture. |
| `rangeInFileName` | Video export: Exported range in file names / Export vidéo : Plage exportée dans les noms de fichiers | true or false | `true` |  | next export (and the export screen's defaults) | End the file name of an export with the part of the replay it holds (Boss_fight_00m10s-00m20s.mp4, with hours for replays of an hour or more). Off keeps the old names (Boss_fight.mp4). |
| `settleOnCuts` | Advanced: Wait for chunks after cuts / Avancé : Attendre les chunks après les coupes | true or false | `true` |  | next export (and the export screen's defaults) | After a cut to another camera, a camera jump or a time shift, hold the export clock until the chunks around the new view are built. The video keeps its exact length; only the export takes longer. |
| `extractFades` | Video export: Fades on an extract / Export vidéo : Fondus sur un extrait | true or false | `true` |  | next export (and the export screen's defaults) | An export of only part of the film fades in and out at its own ends. Off keeps the project's fades where the film starts and ends, so the video is exactly that part of the film. |
| `reuseParts` | Advanced: Reuse unchanged parts / Avancé : Réutiliser les parties inchangées | true or false | `false` |  | next export (and the export screen's defaults) | Keep the parts of a long export (see resumeSeconds) so the next export of the same range with the same settings only renders again the parts whose shots changed. Costs disk space: up to 4 sets per replay. |
| `exportFrame` | Video export: Export frame / Export vidéo : Cadre d'export | true or false | `false` |  | at once | Show the edges of the export picture over the editor's view when its format is clearly not the window's (vertical, square, cinema). Never in the video. |
| `safeZones` | Video export: Safe-zone guides / Export vidéo : Repères des zones sûres | true or false | `false` |  | at once | Draw the safe-zone guides of the export format over the editor's view and the export screen. Never in the video, where text titles keep inside the title area instead. |
| `modClocksFollowVideo` | Advanced: Mod effects follow the video / Avancé : Effets des mods au rythme de la vidéo | true or false | `false` |  | next export (and the export screen's defaults) | During an export, effects that mods animate by real time (fades, smoothing, refresh rates) follow the video's time instead of the rendering speed. |
| `jumpDistance` | Advanced: Camera jump distance (blocks) / Avancé : Distance d'un saut de caméra (blocs) | number | `16.0` | 1.0 to 100000.0 | next export (and the export screen's defaults) | Blocks the camera must move between two frames to count as a jump (rotation never counts). |
| `pngSequence` | Video export: PNG sequence / Export vidéo : Séquence PNG | true or false | `false` |  | next export (and the export screen's defaults) | Export a folder of PNG pictures (one per frame, sound as a WAV file) instead of an MP4 video. |
| `soundOnly` | Video export: Sound only (WAV) / Export vidéo : Son seul (WAV) | true or false | `false` |  | next export (and the export screen's defaults) | Export the sound alone, as a WAV file: the range is played through for the camera, no picture is written. |
| `transparent` | Video export: Transparent background / Export vidéo : Fond transparent | true or false | `false` |  | next export (and the export screen's defaults) | PNG sequence only: clear the background to transparent (keying without a green screen). |
| `background` | Video export: Transparent background removes / Export vidéo : Le fond transparent retire | one of | `SKY` | `SKY` (Sky / Ciel), `SKY_AND_WORLD` (Sky and world / Ciel et monde) | next export (and the export screen's defaults) | What a transparent export removes: SKY (sky and clouds) or SKY_AND_WORLD (only entities stay). |
| `motionBlur` | Video export: Motion blur shutter / Export vidéo : Obturateur du flou de mouvement | number | `0.0` | 0.0 to 1.0 | next export (and the export screen's defaults) | Motion blur at export: fraction of a frame the shutter stays open (0 = off, 0.5 = film look). |
| `motionBlurSamples` | Video export: Motion blur samples / Export vidéo : Échantillons du flou de mouvement | whole number | `8` | 2 to 16 | next export (and the export screen's defaults) | Sub-frames rendered and averaged for each frame with motion blur (more is smoother and slower). |
| `keepLiveSound` | Video export: Keep live sound during exports / Export vidéo : Garder le son en direct pendant les exports | true or false | `false` |  | next export (and the export screen's defaults) | Let the sounds already playing go on when an export starts (music of other mods). Off stops them, as before. The video's sound is built from the replay either way and never hears them. |

## editor

**Editor** / **Éditeur**. Replay editor.

| Key | On screen (EN / FR) | Type | Default | Limits or choices | Takes effect | What it does |
|---|---|---|---|---|---|---|
| `previewMode` | Editor: Fast editor preview / Éditeur : Aperçu rapide de l'éditeur | true or false | `false` |  | at once | Fast preview while the editor is open: the world renders at half size and a short render distance. Exports always render at full quality. |
| `interfaceScale` | On screen: Interface size / À l'écran : Taille de l'interface | whole number | `0` | -1 to 8 | at once | Size of the Just Replay screens: 0 = Auto (the largest scale that keeps 640 x 360 pixels, never above the game's), -1 = the game's GUI scale, 1 to 8 = a fixed scale. The game's own option is never changed. |
| `mode` | Editor: Editor mode / Éditeur : Mode de l'éditeur | one of | `SIMPLE` | `SIMPLE` (Simple / Simple), `ADVANCED` (Advanced / Avancé) | at once | SIMPLE shows the essentials of the replay editor with big controls; ADVANCED shows every tool. Switching keeps all the work done in either mode. |
| `eyebrows` | Editor: 3D eyebrows / Éditeur : Sourcils 3D | true or false | `false` |  | at once | 3D eyebrows on the actors and recorded players that have them switched on, moving with their voice and expressions. Off: no brows are drawn and they cost nothing; the settings of each character are kept. |
| `autosaveMinutes` | Editor: Automatic versions (minutes) / Éditeur : Versions automatiques (minutes) | whole number | `5` | 0 to 120 | at once | Minutes between two automatic versions of a project while it changes (0: off). |
| `autosaveKeep` | Editor: Versions kept / Éditeur : Versions gardées | whole number | `20` | 1 to 200 | at once | Versions kept for each project, automatic and saved by hand together; the oldest go first. |
| `textParticleBudget` | Advanced: Particle text budget (editor) / Avancé : Budget des textes en particules (éditeur) | whole number | `8000` | 500 to 14000 | at once | Most particles the particle texts show at once in the editor; past it the texts get lighter, never cut. The game's Particles option lowers it (Decreased: half, Minimal: a quarter). Exports always draw them in full. |
| `compositionPreview` | Advanced: Preview quality (Compositions) / Avancé : Qualité de l'aperçu (Compositions) | one of | `HALF` | `FULL` (Full / Complète), `HALF` (Half / Moitié), `QUARTER` (Quarter / Quart) | at once | Size of the composition preview in the editor: FULL, HALF or QUARTER of each side. Exports always compose at FULL. |
| `compositionCacheMb` | Advanced: Composition cache (MB) / Avancé : Cache des compositions (Mo) | whole number | `128` | 16 to 2048 | at once | Memory in MB the composition preview may keep in composed frames, so a frame seen again draws at once. |

## livePhoto

**Live photo** / **Photo en direct**. Photo mode in the running game (key or pause menu).

| Key | On screen (EN / FR) | Type | Default | Limits or choices | Takes effect | What it does |
|---|---|---|---|---|---|---|
| `exitOnDamage` | Photos: Leave when hurt / Photos : Quitter en cas de dégâts | true or false | `true` |  | next live photo session | Leave the live photo mode at once when the player is hurt. Death, teleports, dimension changes and disconnects always end it. |
| `cameraDistance` | Photos: Camera distance (blocks) / Photos : Distance de la caméra (blocs) | number | `4.0` | 0.5 to 4.0 | next live photo session | Blocks the camera may go from the player's eyes on a multiplayer world, 4 at most; on a single player world that is not open to the network the camera is free. |
| `saveTo` | Photos: Save photos to / Photos : Enregistrer les photos dans | one of | `PHOTOS` | `PHOTOS` (Photos / Photos), `SCREENSHOTS` (Screenshots / Captures d'écran), `CLIPBOARD` (Clipboard / Presse-papiers) | next live photo taken | Where live photos go: PHOTOS (justreplay/exports/photo), SCREENSHOTS (the game's screenshots folder) or CLIPBOARD (copied as a picture, no file kept; when the copy fails the file stays in the photo folder). |

## mcp

**MCP server (AI assistants)** / **Serveur MCP (assistants IA)**. MCP server (Model Context Protocol): lets AI assistants on this computer see and drive Just Replay.

| Key | On screen (EN / FR) | Type | Default | Limits or choices | Takes effect | What it does |
|---|---|---|---|---|---|---|
| `enabled` | AI and services: Start the MCP server / IA et services : Démarrer le serveur MCP | true or false | `false` |  | at once | Start the MCP server, so AI assistants and other MCP clients on this computer can see and drive Just Replay: read your replays, the open project and its markers, play and edit the replay, record and export. It only listens on 127.0.0.1 (this computer, never the network) and every request must carry the token below. Off by default. |
| `port` | Advanced: Port / Avancé : Port | whole number | `24464` | 1024 to 65535 | at once | Port of the MCP server. Clients connect to http://127.0.0.1:<port>/mcp. |
| `token` | AI and services: Access token / IA et services : Jeton d'accès | text | `""` |  | at once | Access token. MCP clients send it in the header 'Authorization: Bearer <token>'. A random one is written here when the server first starts; empty this value to get a new one. At least 16 characters (letters, digits, - _ . ~ + / =), a shorter one is replaced. Keep it to yourself. |
| `timeoutSeconds` | Advanced: Answer timeout (seconds) / Avancé : Délai de réponse (secondes) | whole number | `30` | 1 to 600 | at once | Longest wait, in seconds, for the game to answer one request (while a world loads, for instance). Past it the request fails with an error the client can show. |
| `allowedOrigins` | Advanced: Allowed browser origins (comma separated) / Avancé : Origines de navigateur autorisées (séparées par des virgules) | list of texts | `empty` |  | at once | Web pages allowed to call the server from a browser, as origins such as http://localhost:6274 (the MCP Inspector). Desktop and command line clients send no origin and need nothing here. |
| `readOnly` | AI and services: Read only (refuse every change) / IA et services : Lecture seule (refuser toute modification) | true or false | `false` |  | at once | Only let MCP clients look: every tool that changes something (playback, the edit, recordings, exports) is refused, the read and observation tools keep working. |
| `allowDestructive` | AI and services: Allow deleting files (replays, exports) / IA et services : Autoriser la suppression de fichiers (replays, exports) | true or false | `false` |  | at once | Let MCP clients delete saved replays and exported videos for good. Off by default: such calls are refused and nothing is deleted. Changes to the edit of a replay stay undoable either way. |

## timeline

**Full timeline** / **Timeline complète**. Full timeline of the replay editor (display only, never saved in a project).

| Key | On screen (EN / FR) | Type | Default | Limits or choices | Takes effect | What it does |
|---|---|---|---|---|---|---|
| `classicTracks` | Advanced: Classic tracks / Avancé : Pistes classiques | true or false | `false` |  | next time the editor opens | Show the old fixed tracks (cuts, camera, selected actor...) instead of the full timeline in the advanced editor. |
| `height` | Advanced: Timeline height (pixels) / Avancé : Hauteur de la timeline (pixels) | whole number | `96` | 24 to 600 | at once | Height of the full timeline in GUI pixels. Drag the top edge of the timeline to change it. |
| `rowSize` | Editor: Row size / Éditeur : Taille des lignes | one of | `NORMAL` | `COMPACT` (Compact / Compacte), `NORMAL` (Normal / Normale), `LARGE` (Large / Grande) | at once | Row size of the full timeline: COMPACT, NORMAL or LARGE. |
| `timeUnit` | Editor: Time unit / Éditeur : Unité de temps | one of | `SECONDS` | `SECONDS` (Seconds / Secondes), `TICKS` (Ticks / Ticks), `FRAMES` (Frames / Images) | at once | How times are shown and typed on the timeline: SECONDS, TICKS or FRAMES (at the export frame rate). |
| `snapPlayHead` | Editor: Snap to the play head / Éditeur : Aimanter à la tête de lecture | true or false | `true` |  | at once | Dragged blocks and keys snap to the play head. |
| `snapKeys` | Editor: Snap to keys / Éditeur : Aimanter aux images clés | true or false | `true` |  | at once | Dragged blocks and keys snap to other keys. |
| `snapEdges` | Editor: Snap to block edges / Éditeur : Aimanter aux bords des blocs | true or false | `true` |  | at once | Dragged blocks and keys snap to the edges of other blocks. |
| `snapCuts` | Editor: Snap to cuts / Éditeur : Aimanter aux coupes | true or false | `true` |  | at once | Dragged blocks and keys snap to cuts. |
| `snapBeats` | Editor: Snap to beats / Éditeur : Aimanter aux temps | true or false | `true` |  | at once | Dragged blocks and keys snap to the beats of the music. |
| `snapMarkers` | Editor: Snap to markers / Éditeur : Aimanter aux repères | true or false | `true` |  | at once | Dragged blocks and keys snap to markers. |
| `snapPixels` | Editor: Snap distance (pixels) / Éditeur : Distance d'aimantation (pixels) | whole number | `6` | 0 to 30 | at once | Distance in GUI pixels within which a dragged item snaps (0: off). |
| `previewWhileDragging` | Editor: Preview while dragging / Éditeur : Aperçu pendant le glissement | true or false | `true` |  | at once | While a block edge or a key is dragged, the world shows the time under the mouse, then goes back to the play head. |
| `stretchKeys` | Editor: Stretch keys with blocks / Éditeur : Étirer les images clés avec les blocs | true or false | `false` |  | at once | When a block gets longer or shorter, stretch the keys inside with it (otherwise they stay where they are). |
| `typedEdgeKeepsLength` | Editor: Typed edge keeps the length / Éditeur : Un bord saisi garde la durée | true or false | `false` |  | at once | When a start or an end is typed on the timeline, keep the length (the block moves) instead of the other edge. |
| `openGroups` | not on the screen | list of texts | `empty` |  | at once | Groups of the full timeline shown open (the others show a one line summary). Changed by clicking a group. |

## workspaces

**Workspaces** / **Espaces de travail**. Workspaces of the replay editor (layout and keys, never saved in a project).

| Key | On screen (EN / FR) | Type | Default | Limits or choices | Takes effect | What it does |
|---|---|---|---|---|---|---|
| `workspace` | not on the screen | one of | `ALL` | `ALL` (All / Tout), `SCENE` (3D scene / Scène 3D), `ANIMATION` (Animation / Animation), `EDIT` (Edit and effects / Montage et effets), `IMAGE` (Image / Image) | at once | Workspace of the editor: ALL (every panel), SCENE, ANIMATION, EDIT or IMAGE. Changed by the bar at the top of the editor. |
| `workspaceModes` | not on the screen | list of texts | `empty` |  | at once | Simple or advanced mode of each workspace, as WORKSPACE=SIMPLE or WORKSPACE=ADVANCED (unlisted: the editor's mode). |
| `openTabs` | not on the screen | list of texts | `empty` |  | at once | Last open tab of each workspace and mode, as WORKSPACE.MODE=tab. |
| `foldedSidebars` | not on the screen | list of texts | `empty` |  | at once | Workspaces whose sidebar is folded away. |
| `sidebarWidths` | not on the screen | list of texts | `empty` |  | at once | Width of the sidebar of each workspace in GUI pixels, as WORKSPACE=width. Drag the edge of the sidebar to change it. |
| `hiddenHighlights` | not on the screen | list of texts | `empty` |  | at once | Kinds of highlights left out of the list and of the timeline: DEATH, KILL, BOSS, ADVANCEMENT, EXPLOSION, LOW_HEALTH, FALL, FIGHT. |
| `highlightsByImportance` | not on the screen | true or false | `false` |  | at once | Sort the highlights by importance instead of by time. |
| `keys` | not on the screen | list of texts | `empty` |  | at once | Editor keys changed from their default, as action=modifiers:key (GLFW key code; modifiers Shift 1, Ctrl 2, Alt 4). Changed in the editor's shortcuts screen. |

## drive

**AI driving** / **Conduite par IA**. AI driving: lets MCP clients play your character in a real game.

| Key | On screen (EN / FR) | Type | Default | Limits or choices | Takes effect | What it does |
|---|---|---|---|---|---|---|
| `allowDriving` | AI and services: Let AI assistants drive my player / IA et services : Laisser les assistants IA conduire mon joueur | true or false | `false` |  | at once | Let AI assistants connected to the MCP server play your character in a real game, in singleplayer and on a server: walk, look, jump, sneak, sprint, use and attack, change item, open the inventory, follow a path. It goes through the same keys and mouse a person uses, at normal speed and reach, and never does what you could not do by hand. 'AI driving' shows on screen while it plays; the stop key (Backspace by default), any movement key, a click or moving the mouse takes the controls back at once. On a server, its rules about automation and bots apply to you. Needs the MCP server on. Off by default. |

## compat

**Mod integrations** / **Intégrations de mods**. Integrations with other mods, one switch per mod id. An integration that fails turns itself off until the
next start and says so in the log; set it to false here to keep it off. Changes apply at the next start.

One switch per supported mod, `true` by default, shown under Other mods only when that mod is installed and labelled with its name. Takes effect at the next game start.


