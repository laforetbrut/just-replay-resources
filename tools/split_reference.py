#!/usr/bin/env python3
"""Splits the tool reference the mod generates into one file per theme, so an assistant reads 10 to 30 KB instead of
the whole 220 KB, and writes a short index.

The mod writes skills/just-replay/references/tools.md (tools/gen_mcp_reference.py of the mod, copied here as is).
This script reads that file and writes:

  skills/just-replay/references/tools.md          the index: themes, when to read each, the tools of each
  skills/just-replay/references/tools/<theme>.md  the tools of one theme, text unchanged

Usage:
  python3 tools/split_reference.py --source PATH     split the mod's tools.md (PATH) and write the files
  python3 tools/split_reference.py --source PATH --check
                                                    exit 1 when the written files differ from that split
  python3 tools/split_reference.py --check          exit 1 when the written files are not whole: a theme file
                                                    missing, a tool absent, listed twice or not in the index,
                                                    or the tool count of the index wrong (no mod needed)
  python3 tools/split_reference.py --self-check     prove --check turns red on a damaged copy and green on a good one

A tool that no theme claims goes to "other" and is named in a warning: add it to THEMES.

Author: vyrriox
"""
import argparse
import re
import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REFS = REPO / "skills" / "just-replay" / "references"
INDEX = REFS / "tools.md"
FOLDER = REFS / "tools"

# theme id: (title, when to read it, tools in the order they are shown)
THEMES = {
    "look": (
        "Reading and looking",
        "first calls of every film: state, project, entities, ground, pictures, checks of a shot",
        ["get_state", "list_replays", "get_project", "list_markers", "get_marker", "find_highlights", "list_files", "get_screen",
         "list_entities", "get_entity", "get_entity_track", "list_players", "get_world", "get_block", "ground_height",
         "project_to_screen", "render_frame", "render_frames", "scene_state", "check_camera_path"],
    ),
    "replays": (
        "Replays, project and playback",
        "open, close, play, seek, undo, save, record a new replay, import, rename, replace the whole project, batch",
        ["open_replay", "close_replay", "set_playback", "seek", "undo", "redo", "save_project", "replace_project",
         "batch", "set_editor_view", "set_workspace", "start_recording", "stop_recording", "save_instant_replay",
         "rename_replay", "delete_replay", "import_replay", "edit_marker"],
    ),
    "cameras": (
        "Cameras, cuts and framing",
        "place a camera, a move, a cut or a transition, two people talking, vertical framing, what the camera sees",
        ["set_camera", "edit_camera", "edit_camera_keyframe", "camera_preset", "edit_cut", "cut_on_beats",
         "standard_shots", "camera_view", "get_framing", "set_framing"],
    ),
    "actors": (
        "Actors, entities and emotes",
        "add a character, give it a skin, an item, a walk, a seat, an emote; hide or move a recorded entity; models",
        ["edit_actor", "edit_actor_keyframe", "edit_actor_action", "walk_actor", "seat_actor", "give_action_to_group",
         "edit_entity", "list_emotes", "model_info", "play_model_animation", "key_model_bones", "check_model_animation"],
    ),
    "animation": (
        "Posing, gestures and faces",
        "bodies and faces: gestures, poses, eyebrows and expressions, your own emotes, checks",
        ["animate", "list_animations", "apply_animation", "save_animation", "list_parts", "set_pose_key",
         "edit_pose_keys", "set_pose_layer", "set_part_rig", "mirror_pose", "solve_ik", "save_pose", "apply_pose",
         "save_emote", "edit_emote", "rename_emote", "delete_emote", "check_animation", "preview_pose",
         "edit_face", "list_expressions", "save_expression", "delete_expression"],
    ),
    "lab": (
        "Animation lab",
        "try a gesture or an emote on a test scene away from the project, with views and collision checks",
        ["open_animation_lab", "lab_render", "lab_check", "lab_save", "close_animation_lab"],
    ),
    "effects": (
        "Light, effects and world",
        "lights, particles, shockwaves, flashes, fades, grading, sky, weather, block changes",
        ["edit_light", "edit_scene_fx", "edit_effect", "set_effects", "set_world", "set_world_mood",
         "edit_block_change", "set_volume_keys"],
    ),
    "overlays": (
        "Titles, 2D layers and moving any object",
        "titles and captions on screen, composition layers, move or parent any object of the edit",
        ["edit_overlay", "studio_objects", "studio_edit", "list_compositions", "edit_composition", "edit_comp_layer",
         "edit_comp_effect"],
    ),
    "audio": (
        "Sound, voices, music and subtitles",
        "audio files, game sounds, mix and loudness, beats, voices made by a service, subtitles, scripts",
        ["edit_audio_track", "edit_audio_clip", "set_audio_mix", "detect_beats", "list_media_services",
         "generate_media", "edit_subtitle", "import_script"],
    ),
    "montage": (
        "Timeline, speed, shots and review",
        "whole scenes in one call, shots and storyboards, slow motion, the timeline, the check before an export",
        ["create_shots", "get_shots", "edit_shots", "edit_speed", "timeline_tracks", "timeline_edit", "check_film",
         "contact_sheet", "render_preview"],
    ),
    "export": (
        "Export",
        "export a video or a film, follow it, resume it, the real-size frame, the export folder, sequences",
        ["start_export", "export_film", "get_export", "get_export_settings", "render_export_frame", "cancel_export",
         "get_export_queue", "cancel_queued_export", "list_exports", "resume_export", "delete_export",
         "discard_export", "start_sequence_export", "get_sequence", "cancel_sequence"],
    ),
    "photo": (
        "Photos and thumbnails",
        "a posed picture, a transparent PNG, a thumbnail, studio lights, a live photo",
        ["get_photo", "photo_setup", "photo_render", "list_photo_presets", "save_photo_preset", "apply_photo_preset",
         "photo_lights", "live_photo"],
    ),
    "drive": (
        "Playing the character",
        "film a new scene by walking the player (needs the person's yes)",
        ["drive_status", "drive_move", "drive_look", "drive_jump", "drive_action", "drive_select", "drive_inventory",
         "drive_follow_path", "drive_sequence", "drive_stop"],
    ),
}
OTHER = ("Other tools", "tools this index does not know yet", [])

TOOL = re.compile(r"^### `([a-z_0-9]+)`", re.M)
HEAD = re.compile(r"^## ", re.M)
GENERATED = "Generated from the mod's code: do not edit by hand."


def parse(text):
    """(header lines before the contents, {tool: block text}, tail text after the last tool section)."""
    first = TOOL.search(text)
    if not first:
        sys.exit("no tool found in the source: is it the generated tools.md of the mod?")
    count = re.search(r"^(\d+) tools\.", text, re.M)
    blocks = {}
    matches = list(TOOL.finditer(text))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[m.start():end]
        cut = HEAD.search(block)
        blocks[m.group(1)] = (block[:cut.start()] if cut else block).rstrip() + "\n"
    tail_start = None
    for m in HEAD.finditer(text, matches[-1].start()):
        tail_start = m.start()
        break
    tail = text[tail_start:] if tail_start is not None else ""
    return int(count.group(1)) if count else len(blocks), blocks, tail


def theme_of(tool):
    for key, (_, _, tools) in THEMES.items():
        if tool in tools:
            return key
    return "other"


def build(text, quiet=False):
    """{relative path: content} of the index and of every theme file."""
    count, blocks, tail = parse(text)
    unknown = [t for t in blocks if theme_of(t) == "other"]
    for tool in unknown:
        if not quiet:
            print(f"warning: {tool} is in no theme, written to other.md (add it to THEMES)", file=sys.stderr)
    missing = sorted(t for _, (_, _, tools) in THEMES.items() for t in tools if t not in blocks)
    for tool in missing:
        if not quiet:
            print(f"warning: THEMES lists {tool} but the mod does not have it (removed or renamed)", file=sys.stderr)
    themes = dict(THEMES)
    if unknown:
        themes["other"] = (OTHER[0], OTHER[1], unknown)
    files = {}
    rows = []
    for key, (title, when, tools) in themes.items():
        present = [t for t in tools if t in blocks]
        if not present:
            continue
        body = [f"# {title}", "", f"{len(present)} tools. {GENERATED}", "",
                "Times are ticks (20 a second) unless said. Index of all themes: `../tools.md`.", ""]
        body.append("Tools here: " + ", ".join(f"`{t}`" for t in present) + ".")
        body.append("")
        body += [blocks[t] for t in present]
        files[f"tools/{key}.md"] = "\n".join(body).rstrip() + "\n"
        rows.append(f"- **[{title}](tools/{key}.md)** ({len(present)}): {when}.\n  " +
                    ", ".join(f"`{t}`" for t in present))
    index = ["# Just Replay MCP tools", "",
             f"{count} tools in {len(rows)} files. {GENERATED}",
             "Read the file of the theme you need, not all of them: each tool lists what it may do, its arguments (name,",
             "type, limits, default) and what it answers. `get_state` first, then `list_replays`/`get_project` of "
             "`tools/look.md`.", "",
             "## Themes", ""] + rows + ["", "## Resources and server instructions", "", tail.rstrip(), ""]
    files["tools.md"] = "\n".join(index)
    return files


def disk():
    found = {}
    if INDEX.is_file():
        found["tools.md"] = INDEX.read_text(encoding="utf-8")
    if FOLDER.is_dir():
        for path in sorted(FOLDER.glob("*.md")):
            found[f"tools/{path.name}"] = path.read_text(encoding="utf-8")
    return found


def write(files):
    for stale in FOLDER.glob("*.md") if FOLDER.is_dir() else []:
        if f"tools/{stale.name}" not in files:
            stale.unlink()
    FOLDER.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        (REFS / name).write_text(content, encoding="utf-8", newline="\n")


def compare(expected, actual):
    problems = []
    for name in sorted(set(expected) | set(actual)):
        if name not in actual:
            problems.append(f"{name} is missing")
        elif name not in expected:
            problems.append(f"{name} should not be there")
        elif expected[name] != actual[name]:
            problems.append(f"{name} differs")
    return problems


def whole(files):
    """What a split must satisfy without the mod: every tool once, in the index, counts right."""
    problems = []
    index = files.get("tools.md", "")
    seen = {}
    for name, content in files.items():
        if name == "tools.md":
            continue
        tools = TOOL.findall(content)
        for tool in tools:
            seen.setdefault(tool, []).append(name)
        listed = re.search(r"^Tools here: (.*)\.$", content, re.M)
        names = re.findall(r"`([a-z_0-9]+)`", listed.group(1)) if listed else []
        if names != tools:
            problems.append(f"{name}: the tool list at its top does not match its tools")
        if not re.search(rf"^- \*\*\[[^\]]+\]\({re.escape(name)}\)\*\* \({len(tools)}\)", index, re.M):
            problems.append(f"{name}: not in the index, or the index gives another tool count")
    for tool, where in seen.items():
        if len(where) > 1:
            problems.append(f"{tool} is in {len(where)} files")
        if f"`{tool}`" not in index:
            problems.append(f"{tool} is not named in the index")
    total = re.search(r"^(\d+) tools in (\d+) files", index, re.M)
    if not total:
        problems.append("the index does not say how many tools there are")
    elif int(total.group(1)) != len(seen) or int(total.group(2)) != len(files) - 1:
        problems.append(f"the index says {total.group(1)} tools in {total.group(2)} files, the folder has "
                        f"{len(seen)} in {len(files) - 1}")
    return problems


def self_check():
    sample = "# Just Replay MCP tools\n\n2 tools.\n\n## One\n\n### `get_state` (x)\n\nbody\n\n### `edit_cut` (y)\n\nbody2\n\n" \
             "## Resources\n\n- `justreplay://state`: a\n"
    good = build(sample, quiet=True)
    if whole(good):
        print("self-check: a good split is refused:", whole(good))
        return 1
    broken = dict(good)
    broken["tools/cameras.md"] = broken["tools/cameras.md"].replace("### `edit_cut`", "### `edit_cuts`")
    if not whole(broken):
        print("self-check: a damaged theme file passes")
        return 1
    short = {k: v for k, v in good.items() if k != "tools/look.md"}
    if not whole(short):
        print("self-check: a missing theme file passes")
        return 1
    if not compare(good, short):
        print("self-check: compare does not see a missing file")
        return 1
    print("self-check: ok (good split green, three damaged splits red)")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--source", help="the tools.md generated by the mod")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        return self_check()
    if args.source:
        files = build(Path(args.source).read_text(encoding="utf-8"))
        if args.check:
            problems = compare(files, disk())
        else:
            write(files)
            print(f"wrote {len(files)} files, {sum(len(v) for v in files.values()) // 1024} KB")
            return 0
    elif args.check:
        problems = whole(disk())
    else:
        parser.error("give --source PATH, or --check")
    if problems:
        print("\n".join(problems))
        return 1
    print(f"tools reference is whole ({len(disk()) - 1} theme files)" if not args.source else "tools reference matches the source")
    return 0


if __name__ == "__main__":
    sys.exit(main())
