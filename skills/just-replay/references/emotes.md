# Ready emotes

371 emotes in `emotes/` (files `af_<name>.json`, format `justreplay_emote` 1): short body animations for
player actors. Each one is an emote of the mod, the same kind `save_emote` writes, so it plays with a
`CUSTOM_EMOTE` action and can be opened in pose mode (`edit_emote`) and changed.

## Put them in the game

1. Copy the files you need (or the whole `emotes/` folder content) into the `justreplay/emotes/` folder of the game
   directory, next to `justreplay/exports/` (`get_sequence` and `list_exports` show where the exports go). Ask the
   person first, and copy with a shell command only when you have one; otherwise tell them to drop the files in.
2. No restart: the folder is read again when `list_emotes` asks, at most once a second. A file that cannot be read
   is listed there with the reason.
3. `list_emotes {}` gives the ids. The id of a file is its name without `.json`: `af_talk_a`. It also gives the
   length in ticks and whether the emote loops or holds its last pose.

Copy only what the film uses: 371 ids make a long answer. `list_emotes` shows the built-in `justreplay:` emotes too.

## Play one on an actor

`edit_actor_action {"action": "add", "actor": "Alex", "tick": 120, "type": "CUSTOM_EMOTE", "param": "af_talk_a",
"duration": 100}`

- `param` is the id, or `id|speed` (`af_talk_a|1.25` plays 25 % faster, never below 0.05).
- `duration` is how long the action lasts, in ticks. A **loop** (L below) repeats until then. A **hold** (H) plays
  its length once and keeps the last pose until the action ends.
- `blend` (0 to 40, default 4) is the crossfade from the previous pose or emote; the next emote hands over the pose it
  ended on, so chained emotes never flash the plain pose. Raise it to 8 or 10 for a calm change, 0 for a cut.
- `clipFrom` and `clipTo` play only a part of the emote (ticks of the emote itself).
- Chain two emotes by giving the second a `tick` right where the first ends.
- For a line of dialogue, play a `talk_*` emote for the length of the voice clip, then a listening or idle emote.
- Emotes only turn limbs. Walking to a place is `walk_actor`, sitting on a seat is `seat_actor`, props are
  `edit_actor` `mainHand` and `offHand`. An emote that keys the legs does not follow a path (see Move).

Check the result with `render_frames` at the start, middle and end of the action, and `check_film` before export.
To look at an emote alone on a neutral actor, `open_animation_lab` is the place (`tools.md`).

## What the letters mean

`L 50` is a loop of 50 ticks (2.5 s); `H 40` a hold of 40 ticks that keeps its last pose. Names ending in `_rod`
are made for a fishing rod in the hand, `_bucket` for a bucket, `_sit` for a seated actor, `_l` and `_r` for the left
and right side. `_b` holds a bottle in the right hand, `_bkt` a bucket resting on the knee, `_low` keeps the held item low
at the side, `_m` is the mirrored gesture. Every file name starts with `af_`.

## By use

### Talk and present

Standing, looping. Pair with a voice clip or `talk_*` subtitles; vary the emote between lines so nobody repeats one gesture.

`talk_a` L 50, `talk_a_rod` L 50, `talk_a_bucket` L 50, `talk_b` L 46, `talk_hold` L 50, `talk_l` L 50, `talk_ticket` L 50, `tell_a` L 60, `tell_a_rod` L 60, `tell_a_bucket` L 60, `tell_old` L 30, `mic` L 50, `presenter` H 40, `present_left` H 40, `present_items` H 60, `rant_arms` L 16, `rant_point` L 10, `shout_cupped` L 24, `proud_shout` L 14, `count` L 20, `whistle` H 24, `talk_a_low` L 50, `talk_a_m` L 50, `talk_b_low` L 46, `talk_b_m` L 46, `drunk_talk` L 32, `smoke_talk` H 40, `whisper` H 40, `lean_in` H 40, `read_letter` H 40, `toolbox_raise` H 40, `kneel_show_sample` H 60, `rant_point_low` L 14, `cover_ears_hum` L 44, `stare_upside_down` H 40, `look_at_own_clothes` H 60, `show_him_talking` H 40, `sit_stiff` H 20, `stare_back_upside_down` H 40

### Listen and look

Quiet loops and holds for the person who is not speaking. `listen` is for a seated actor, `listen_stand` for a standing one.

`listen` L 40, `listen_l` L 80, `listen_r` L 80, `look_around_hold` L 48, `slow_look` H 130, `look_down` H 60, `binoculars` H 40, `lookout` H 80, `peek` L 60, `listen_stand` L 64, `look_watch` H 40, `window_peer` L 40, `nod_grave` H 40, `squint_at` H 60, `sit_look_behind_r` H 40, `sit_look_behind_l` H 40

### Stand and wait

Idle bodies for the background and the moments between lines.

`idle` L 60, `idle_bounce` L 32, `idle_hold` L 60, `idle_rod` L 60, `hunched` L 32, `bored` L 44, `arms_crossed` H 40, `hands_on_hips` H 40, `bar_lean` L 60, `lounge` L 60, `statue` H 20, `hammer_idle` L 50, `innocent` L 24, `swagger` L 28, `strut` L 16, `nervous_fidget` L 12, `scratch_head` L 16, `idle_b` L 60, `wait_proud` H 40, `stiff_as_post` H 40, `toolbox_hold` H 40, `drunk_stand` L 48, `smoke_idle` L 80, `sad_stand` L 80, `sad_line_sway` L 60, `tied_wiggle` L 12

### React

A single beat of surprise, doubt, joy or shame; most hold their last pose.

`shrug` H 28, `shrug_rod` H 28, `shrug_bucket` H 28, `shock` H 40, `shock_rod` H 40, `shock_bucket` H 40, `facepalm` H 44, `facepalm_l` H 44, `facepalm_rod` H 44, `laugh` L 16, `nope` L 20, `eureka` H 40, `caught` H 60, `despair` H 40, `shy` L 20, `smitten` L 32, `sneeze` H 30, `yip` H 24, `wipe_tear` H 30, `head_down_sad` L 80, `recoil_slow` H 40, `no_breath` H 34, `out_of_breath` H 40, `yawn_stretch` H 40, `shiver` L 6, `soaked` L 15, `evil` L 20, `vampire` H 50, `worship` L 40, `divine` L 60, `sit_up_shock` H 24, `shrug_low` H 28, `shrug_m` H 28, `shock_bucket_low` H 40, `laugh_b` L 16, `laugh_bucket` L 16, `oh_oh` H 40, `scream` L 6, `cower` L 6, `cry_in_hands` L 10, `blow_nose` H 32, `lovestruck` L 48, `reach_out_far` H 40, `hiccup` L 18, `cough_b` H 30, `cough_smoker` H 50, `spit` H 30, `touch_ears` H 40, `dust_off_hands` L 8, `cat_claw` H 40, `reach_out_far_l` H 40, `panting` L 14

### Greet and be friendly

Hellos, thanks, gifts and small touches between two actors.

`wave_big` L 12, `bow` H 40, `salute` H 40, `hug` H 40, `hand_on_heart` H 80, `welcome_wide` H 40, `thumbs_up` H 40, `finger_guns` L 20, `pat_shoulder` L 16, `pat_shoulder_l` L 16, `propose` H 54, `offer` H 54, `pet` L 18, `point_far` H 40, `disco_point` L 16, `clap` L 8, `wave_regal` L 28, `wave_exhausted` L 36, `hug_tight` H 44, `pat_down` L 20, `offer_bucket` H 40, `hug_ask` H 44, `pat_over` L 20, `greet_politely` H 60, `hold_back_by_arm` H 60

### Sit and stand up

The actor must already be on the seat (`seat_actor`); `sit_down` and `stand_up` are the way in and out.

`sit_down` H 17, `stand_up` H 18, `stand_up_rod` H 18, `stand_up_bucket` H 18, `sit_edge` L 80, `sit_fish` L 60, `camp_sit` L 75, `blase_sit` L 60, `bravo_sit` H 40, `talk_sit` L 48, `talk_sit_bucket` L 48, `point_sit` H 64, `point_sit_bucket` H 64, `philo_sit` H 50, `philo_sit_bucket` H 50, `zen_sit` H 140, `zen_sit_bucket` H 140, `cough_sit` H 30, `drunk_sit` L 44, `lean_in_sit` H 40, `lean_back_sit` H 40, `scandal_sit` H 56, `deflate_sit` H 40, `toast_sit` H 30, `bravo_sit_b` H 40, `deflate_sit_b` H 40, `drunk_sit_b` L 44, `lean_back_sit_b` H 40, `scandal_sit_b` H 56, `show_sit_b` H 40, `talk_sit_b` L 48, `roof_smoke` L 80

### Fishing

Made for an actor with a fishing rod in the main hand (`edit_actor {"mainHand": "minecraft:fishing_rod"}`).

`cast_sit` H 20, `hook_sit` H 40, `reel_sit` L 8, `land_catch_sit` H 40, `show_sit` H 40, `show_cod_l` H 40, `throw_back_sit` H 22, `toss_side_sit` H 32, `pick_up` H 17, `fight_rod` L 8, `cheer_rod` L 12

### Move

Loops that swing the legs in place. The feet do not follow a path: use them on a slow walker, or let `walk_actor` carry the actor and accept a little sliding.

`walk` L 20, `walk_back` L 24, `run` L 12, `run_back` L 14, `run_love` L 14, `run_panic` L 10, `run_sword` L 12, `stroll` L 28, `march` L 24, `tiptoe` L 36, `tiptoe_item` L 36, `freeze_run` H 50, `freeze_step` H 40, `crawl` L 12, `all_fours` L 40, `tread_point` L 20, `tread_water` L 20, `carpet_surf` L 24, `back_off` L 16, `run_carry` L 12, `vault_over` H 18, `run_look_back` L 12, `wade_run` L 14, `tube_slide_scream` L 12, `tube_slide_complain` L 24, `tube_slide_relaxed` L 40

### Fight and power

Blows, guards, dodges and energy beams. Time the hit to the swing, not to the start of the emote.

`slash` H 26, `smash` H 36, `uppercut` H 26, `punch_flurry` L 6, `punch_hold` H 40, `roundhouse_kick` H 22, `flying_kick` H 30, `box_guard` L 12, `matrix_dodge` H 74, `ki_block` H 40, `beam_charge` L 12, `beam_fire` H 40, `power_up` L 8, `power_release` H 30, `flail` L 8, `flail_air` H 40, `western_hover` L 40, `push_hard` H 40, `knuckle_crack` H 24, `angry_stomp` L 12, `fist_shake` L 16, `fly_dash` H 40, `fly_hover` L 30, `fight_ready` L 12, `punch_l` H 20, `punch_r` H 20, `hit_back` H 20, `throw_rang` H 30, `rally` H 40

### Hit, fall and knocked out

Ends of a fight and accidents. Lying poses turn the body at the feet: check a frame and lower the actor if it floats.

`fall_back_ko` H 40, `ko_lying` L 60, `topple` H 40, `splatted` H 70, `sky_tumble` L 12, `fly_flop` H 40, `flop` L 10, `land_hard` H 16, `dive` H 40, `head_bang_lying` L 12, `stare_lying` H 40, `asleep` L 48, `bonk` H 40, `zapped` L 4, `goo_shake` L 6, `trapdoor_drop` H 20, `cling_to_edge` L 14, `cling_and_slip` H 24, `drop_flat_back` H 40

### Party and poses

Cheers, victory and still poses (a hold is a good photo pose).

`cheer` L 12, `jump_joy` L 14, `victory_pump` L 10, `dab` H 40, `biceps` H 44, `pose_hero` H 40, `pose_peace` H 40, `pose_lean` H 40, `pose_up` H 40, `sip` L 32, `sommelier` L 62, `drink_stand` L 40, `cheer_b` L 12, `glam_pose` H 40, `point_sky` H 40, `toast_b` H 30, `sip_b` L 40, `pour_b` H 30, `dinner_sit` L 48, `dinner_upside_down` L 48

### Work and props

Keyboard, phone, food, pouring, carrying; several expect a prop in the hand.

`type` L 12, `type_tired` L 40, `write` L 22, `pc_play` L 16, `pc_win` H 40, `vr` L 30, `check_phone` L 48, `phone_call` L 40, `eat` L 38, `cream` L 24, `serve` L 24, `pour_bucket` H 40, `pour_ground_l` H 40, `pour_stand` H 30, `set_down` H 26, `carpet_throw` H 28, `unroll_on_counter` H 24, `feet_rub` L 20, `lava_throw` H 28, `light_from_bucket` H 70, `hair` H 64, `kneel_one` H 40, `yank` H 40, `hold_head_bucket` H 40, `grab_eat` H 40, `napkin` H 26, `shampoo` L 16, `open_suitcase` H 40, `kick_open` H 40, `smoke_drag` H 60, `lean_light` H 52, `warm_hands_ground` L 60, `lift_wait` L 80, `press_button` H 24, `fill_form` L 22, `stroke_floor` L 36, `hold_up_three` H 40

### Two on a bench

Seated side by side (`seat_actor` first), an episode's worth of conversation: `_l` turns to a neighbour on the left, `_r` to one
on the right. The `_bkt` ones keep a bucket in the hand.

`bench_talk_l` L 32, `bench_talk_r` L 32, `bench_talk_r_bkt` L 32, `bench_talk2_l` L 40, `bench_talk2_r` L 40, `bench_listen_l` L 64, `bench_listen_r` L 64, `bench_listen_r_bkt` L 64, `bench_shrug_l` H 40, `bench_shrug_r` H 40, `bench_shrug_r_bkt` H 40, `bench_recoil_l` H 40, `bench_recoil_r` H 40, `bench_recoil_r_bkt` H 40, `bench_think_l` H 40, `bench_think_r` H 40, `bench_think_r_bkt` H 40, `bench_count_l` H 40, `bench_count_r` H 40, `bench_count_r_bkt` H 40, `bench_point_back_l` H 40, `bench_point_back_r` H 40, `bench_point_back_r_bkt` H 40, `bench_watch_l` H 40, `bench_far` H 40, `bench_far_bkt` H 40, `bench_follow` H 120, `bench_follow_bkt` H 120, `bench_bucket_up_r_bkt` H 40

### On all fours

For somebody who plays an animal. `fox_stands_up` and `fox_caught_back_down` go from all fours to two legs and back; play `yip`,
`crawl` and `all_fours` (above) between them.

`fox_sad` L 48, `fox_whimper` H 44, `fox_stands_up` H 100, `fox_caught_back_down` H 70, `fox_whimper_long` H 68, `fox_petted` L 20, `scratch_ground` L 12

### Other

Odd ones: look at a frame before using them.

`strain` H 44, `flap` L 9, `perch` L 48

## Arms through the head

The mod's animation check (`check_animation`, the one pose mode uses) finds arms or hands that go 4 pixels or more
into the head at some tick in these 18 emotes: `throw_back_sit`, `fall_back_ko`, `topple`, `run_panic`, `sit_up_shock`,
`ko_lying`, `slash`, `hair`, `flail`, `fly_flop`, `sky_tumble`, `dab`, `hold_head_bucket`, `vr`, `lounge`, `flail_air`,
`cheer_rod`, `cheer`. Just Replay 1.4.7 has an arm guard: whatever moves an actor's arms, a last check before the model is
drawn turns an arm that goes into the head (or the 3D brows) just enough to clear it. All 18 were played on Steve and
Alex skins and looked at in frames on 1.4.7: no hand goes through the head. `hair`, `facepalm`, `hold_head_bucket`, `vr` and
`dab` put a hand on the head or the face on purpose and look right; the guard lets a hand rest on the face but not
through a brow. The files are unchanged: the check still lists them, because it reads the animation before the guard.

Five more emotes give the same warning. `touch_ears`, `napkin` and `shampoo` put the hands on the head on purpose, `bonk` drops
something on it, and `cheer_b` is `cheer` with a bottle: look at a frame before you use them close up.

On a mod older than 1.4.7 the same emotes can put a hand into the head: look at the frames and use another emote or
another camera angle. Other things worth a look on a frame: a few emotes push a neck, a waist or a wrist past its limit
(`af_yip`, `af_all_fours`, `af_crawl`, `af_fly_dash`, `af_matrix_dodge`, `af_thumbs_up`, `af_fox_stands_up`, `af_fox_caught_back_down`, `af_fox_whimper`, `af_zapped`, `af_oh_oh`,
`af_hit_back`, `af_goo_shake`, `af_throw_rang`): the game plays them as made.

## Sitting and lying

- A seated emote (`*_sit`): put the actor on a seat first with `seat_actor` (it reads the block under the hips, a
  plank, a slab, stairs, a chair), then play the emote. The hips rest on the seat; `scene_state` then says the feet
  are `sunk`, which is the pose's own lift and is right.
- A lying emote (`fall_back_ko`, `ko_lying`, `topple`) rests on the ground without any change of height.
- Gestures that use the hands (`talk_*`, `present_*`, `shrug`) read well from 2.5 blocks; farther the arms are small,
  closer the head fills the frame and a hand near the face matters: look at the frame.
