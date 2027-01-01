# Directing: how to make it look like a film

Short rules, each tied to the tool that does it. Read it when you plan the shots, before building. Examples 7, 8 and 9
of `examples.md` apply it to a trailer, a joke and a single long shot.

## Shot values

| Shot | Frames | Camera distance from a player (feet to head 1.8 blocks) | `fov` | Use it for |
|---|---|---|---|---|
| Wide / establishing | the place, people are small | 12 to 40 blocks, 3 to 15 high | 60 to 70 | where we are; first and last shot |
| Medium (full body) | head to feet with air around | 4 to 6 | 50 to 60 | action, walking, a gesture that needs the arms |
| Medium close (waist up) | head and torso | 2.5 to 3.5 | 45 to 50 | talking, reacting |
| Close-up | head and shoulders | 1.8 to 2.5 | 40 to 45 | a line, a face, an eyebrow |
| Detail | a hand, an item, a block | 1 to 1.5 | 35 to 40 | the sword, the lever, the sign |

- Cameras sit at the eye. A close-up looks at the head: aim at the feet plus 1.6 (`lookAt` point of `set_camera`, or
  `lookAtEntity`, which aims at the eyes), never at the feet.
- Keep every camera at least 1.5 blocks from a face. Nearer, the camera enters the skin (`camera_in_entity`).
- A low camera (eye at the character's waist, pitch up 5 to 10) makes someone powerful; a high one (3 blocks up, pitch
  down 20) makes them small. Eye level for dialogue.
- Show the place in the first shot, then go in. Never open on a close-up of nothing.

## Shot length and rhythm

At 20 ticks a second:

| Rhythm | Shot length | Cuts |
|---|---|---|
| Calm, establishing | 80 to 160 ticks (4 to 8 s) | slow dissolve or none |
| Dialogue | 40 to 100 ticks, cut to the speaker | hard cut, 5 ticks after the line ends |
| Action | 12 to 40 ticks, shorter as it builds | hard cuts, one dissolve at most |
| Music | one bar or half a bar, on the beat | `cut_on_beats` |

- A shot is at least 20 ticks unless it is a beat cut. A shot that moves needs at least 60 ticks to read the move.
- Vary sizes: wide, medium, close. Two cuts in a row between nearly the same framing look like a jump: change the
  size by one step or the angle by 30 degrees or more.
- End on the biggest or the quietest image, with `set_effects {"fadeOut": 12}`.
- Count the film: shots times their length equals the length you promised (20 seconds is 400 ticks).

## The 180 degree rule

Two people talking have an invisible line between them. Keep every camera on one side: A is always on the left of the
picture and B on the right, so they seem to face each other. `standard_shots` does this and reports `ruleKept` and
`crossings`. By hand, give all the cameras the same side of the line (the sign of the cross product stays the same)
and cross it only with a wide shot, a moving camera that crosses on screen, or a cut away.

Movement keeps its direction too: someone who runs to the right leaves the picture on the right and enters the next
shot from the left.

## Moving the camera

- A move needs a reason: reveal (crane up), follow (FOLLOW camera), build tension (slow dolly in), show a place
  (orbit, travelling). Otherwise keep the camera still: a static shot of a good composition is never wrong.
- Presets: `camera_preset` `ORBIT` (a character, 120 to 160 degrees), `CRANE` (reveal a build), `TRAVELLING` (side
  move along a facade or a walk), `DOLLY_ZOOM` (a shock, short), `ESTABLISHING` (wide opener).
- Speed of a move: an orbit of 140 degrees takes 100 to 140 ticks; faster than 40 degrees a second looks nervous.
- `handheld` (`walking`, `running`) on a FOLLOW camera for a carried feel; never on a title or a close-up of text.
- Rule of thirds: put the eyes on the upper third line. `edit_camera {"focusOn": "actor:<id>"}` keeps the
  face sharp; `project_to_screen` tells where the subject lands.
- Always `check_camera_path {"camera": "project"}` after a move, then look at the first, middle and last frame.

## Vertical (9:16)

A vertical frame is about a third as wide as a 16:9 one, so a camera placed for 16:9 cuts the sides. Stand farther, not
much: a two-person action 7 to 9 blocks away with `fov` 60 to 65 (a single person 6 to 7 blocks with `fov` 40, as in
example 6), pitched 8 to 10 degrees down so the sky does not take half the picture, with the camera centred on where
the bodies end up (a fallen actor lies 2 blocks from where he stood), and the action on one line toward the camera. Check at the real shape with `render_export_frame {"aspect": "VERTICAL"}` or `render_frames` at `405x720`.
Titles stay out of the top 15 % and the bottom 20 %. A phone video is 8 to 15 seconds: 180 ticks is 9 seconds.

## Light and mood

- One idea per scene: warm low sun (`set_world {"timeMode": "FIXED", "time": 12000}` and `set_world_mood`), cold night with one lantern,
  stormy (`weather`), neutral day for a showcase.
- Light the face: `edit_light` spot, `aim: "TARGET"` on the actor with `aimPart: "HEAD"`, intensity 2 to 3, cone 25 to
  35. A second, weaker light from the back (rim) separates the person from the background.
- Depth of field (`focusOn` on the camera, in photos too) on a close-up keeps the eyes sharp and the background soft.
  Check with `effects: "none"` frames so you judge the picture, not the blur.
- At most 16 lights are drawn: put them where the camera looks.

## Transitions

- Hard cut: the default, for action and talk.
- `DISSOLVE` of 8 to 12 ticks: time passing, a change of place, the end of a scene. Never between two shots of the same
  place that follow at once.
- Fade to black (`set_effects` or `edit_effect` `FADE`): the end, or a long jump in time. White flash (`FLASH`): an
  impact or a lightning bolt, on the tick of the hit.
- Cut on an action: end a shot while the arm is moving and start the next one mid-move.

## Sound and music

- Place the sound last (cuts and speed first). Voices over music: `set_audio_mix {"duckMusic": true}`.
- Cut on the beat: `detect_beats`, then `cut_on_beats`; a shot lasts one or two bars. Put the big moment (drop, hit,
  title) on a downbeat, with the slow motion ending on the next one (`edit_speed` `slowmo_on_beat`).
- A hit needs its sound on its tick (`edit_audio_clip` with `file: "sound:minecraft:..."` and `anchor: "ENTITY"`).
- Silence is a tool: drop the music for the punchline of a joke.

## Humour

- Setup, beat, payoff: a calm shot, a pause of 15 to 25 ticks, then the surprise. The pause is the joke: do not fill it.
- Show the reaction: after the surprising thing, cut to the face of the witness (close-up, 20 to 30 ticks) and let
  the expression carry it (`edit_face`, `EXPRESSION` action).
- Exaggerate: a bigger gesture, a longer stare, a held pose; a joke played small is lost on a phone screen.
- Timing with a voice: the punchline line is the last of the scene; end the shot 10 ticks after it and cut.
- A running gag works by repetition with a change: same framing, same gesture, different result, three times.

## Gestures and expressions that follow the words

- One gesture per sentence at most, started 2 to 4 ticks before the word it stresses, and a calm emote between.
- Do not repeat the same emote twice in a row for one person; alternate `talk_a` and `talk_b`, or a talk and an idle.
- The listener moves too (`listen`, a nod, `EXPRESSION` surprised on the key word), a little: less than the speaker.
- Brows follow the voice by themselves once the person has switched on the setting "3D eyebrows" (off by default) and
  `edit_face` gave the character brows; add an expression (`EXPRESSION` action, `name|ticks|intensity`) only
  for the beat that must read from far: surprised on a shock, angry on a threat, sad on bad news, skeptical on a lie.
- Hands stay below the chin: an emote whose arm goes up by the head is safe from 1.4.7 on (the arm guard moves it), but still
  check a close-up at the frame where the arm is highest.

## Before you build: write the plan

A line per shot: start tick, length, size, camera (preset or static), what is said or done, the cut. Check the total,
then build in one `batch` or `create_shots`, then look at `contact_sheet`.
