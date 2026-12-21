# Just Replay skill for AI assistants

Author / auteur : vyrriox.

- [English](#english)
- [Français](#français)

---

## English

This folder is an Agent Skill: it teaches an AI assistant how to use the MCP server of Just Replay to make videos
and pictures from your replays (cameras, actors, lights, titles, music, photos on a transparent background,
exports). It follows the open Agent Skills format: `SKILL.md` (a short front matter with `name` and
`description`, then the instructions) and a `references/` folder the assistant reads when it needs it.

- `SKILL.md`: the workflow, the units, quality rules, known limits and the safeguards.
- `references/connect.md`: switching the server on and connecting a client.
- `references/tools.md`: every MCP tool with its arguments, generated from the mod's code at each release.
- `references/examples.md`: six complete examples, from the simplest to the richest: a shot around the player with a
  title, a dialogue in shot and reverse shot, a fight with slow motion and bullet time, a posed photo, a music clip, a
  vertical thumbnail.
- `references/emotes.md` and `emotes/`: 222 ready emotes (`af_*.json`) and a guide to load them and pick one by use.
- `references/recipes.md`: shorter recipes and the video format for each place it is seen.
- `references/setup.md`: help to set the mod up, settings profiles and common problems.
- `references/settings.md`: every setting of the mod, generated from its code.

First switch the MCP server on in the game and connect your assistant to it: see
[references/connect.md](references/connect.md). Or ask your assistant "help me set up Just Replay".

### Install

- **Claude Code**: copy the `just-replay` folder into `~/.claude/skills/` (every project) or into the
  `.claude/skills/` folder of a project. It is picked up at the next start; ask for a video and it is used.
- **Claude.ai and Claude Desktop**: zip the `just-replay` folder (the zip holds the folder, with `SKILL.md`
  inside it), then upload it in **Settings > Capabilities > Skills**. Skills need code execution switched on.
- **Codex**: copy the folder into `~/.agents/skills/` (every repository) or into `.agents/skills/` of a
  repository. Restart Codex if it does not show up.
- **Another assistant**: if it reads the Agent Skills format, put the folder where it looks for skills.
  Otherwise give it `SKILL.md` to read at the start of the conversation ("read this file and follow it"), and the
  files of `references/` when it asks for them.

Copy the folder of the release that matches your mod version: the tool list follows the mod. This one is made for
**Just Replay 1.4.6**.

### Emotes

Copy the `af_*.json` files you want from `emotes/` into the `justreplay/emotes/` folder of the game directory. The game
reads them at once; `list_emotes` shows their ids (the file name without `.json`) and an actor plays one with a
`CUSTOM_EMOTE` action. [references/emotes.md](references/emotes.md) says which to use for talking, listening, reacting,
sitting, fighting or celebrating, and lists the few whose arms cross the head.

### What changed since 1.4.0

Updated tools and settings for 1.4.6 (35 more tools: `check_film`, `contact_sheet`, `standard_shots`, `scene_state`,
`seat_actor`, `walk_actor`, the animation lab, compositions, media services, the export queue...), six complete
examples, quality rules, known limits and the emotes.

---

## Français

Ce dossier est un Agent Skill : il apprend à un assistant IA à se servir du serveur MCP de Just Replay pour faire
des vidéos et des images à partir de tes replays (caméras, acteurs, lumières, titres, musique, photos sur fond
transparent, exports). Il suit le format ouvert Agent Skills : `SKILL.md` (un court en-tête avec `name` et
`description`, puis les consignes) et un dossier `references/` que l'assistant lit quand il en a besoin.

- `SKILL.md` : la marche à suivre, les unités, les règles de qualité, les limites connues et les garde-fous.
- `references/connect.md` : allumer le serveur et y brancher un client.
- `references/tools.md` : chaque outil MCP avec ses arguments, généré depuis le code du mod à chaque version.
- `references/examples.md` : six exemples complets, du plus simple au plus riche : un plan autour du joueur avec un
  titre, un dialogue en champ / contre-champ, un combat avec ralenti et bullet time, une photo posée, un clip musical,
  une miniature verticale.
- `references/emotes.md` et `emotes/` : 222 émotes prêtes (`af_*.json`) et un guide pour les charger et en choisir une
  selon l'usage.
- `references/recipes.md` : des recettes plus courtes et le format vidéo selon l'endroit où elle sera vue.
- `references/setup.md` : l'aide pour régler le mod, des profils de réglages et les problèmes courants.
- `references/settings.md` : chaque réglage du mod, généré depuis son code.

Allume d'abord le serveur MCP dans le jeu et branche ton assistant dessus : voir
[references/connect.md](references/connect.md). Ou demande à ton assistant « aide-moi à régler Just Replay ».

### Installation

- **Claude Code** : copie le dossier `just-replay` dans `~/.claude/skills/` (tous les projets) ou dans le
  dossier `.claude/skills/` d'un projet. Il est pris au prochain démarrage ; demande une vidéo et il sert.
- **Claude.ai et Claude Desktop** : fais un zip du dossier `just-replay` (le zip contient le dossier, avec
  `SKILL.md` dedans), puis envoie-le dans **Paramètres > Fonctionnalités > Skills**. Les skills demandent
  l'exécution de code activée.
- **Codex** : copie le dossier dans `~/.agents/skills/` (tous les dépôts) ou dans `.agents/skills/` d'un dépôt.
  Relance Codex s'il n'apparaît pas.
- **Un autre assistant** : s'il lit le format Agent Skills, mets le dossier là où il cherche ses skills. Sinon,
  donne-lui `SKILL.md` à lire en début de conversation (« lis ce fichier et suis-le »), et les fichiers de
  `references/` quand il les demande.

Prends le dossier de la version qui correspond à ton mod : la liste des outils suit le mod. Celui-ci est fait pour
**Just Replay 1.4.6**.

### Émotes

Copie les fichiers `af_*.json` que tu veux depuis `emotes/` dans le dossier `justreplay/emotes/` du dossier du jeu. Le
jeu les lit aussitôt ; `list_emotes` donne leurs identifiants (le nom du fichier sans `.json`) et un acteur en joue une
avec une action `CUSTOM_EMOTE`. [references/emotes.md](references/emotes.md) dit laquelle prendre pour parler, écouter,
réagir, s'asseoir, se battre ou faire la fête, et liste les rares dont les bras traversent la tête.

### Ce qui change depuis la 1.4.0

Outils et réglages mis à jour pour la 1.4.6 (35 outils de plus : `check_film`, `contact_sheet`, `standard_shots`,
`scene_state`, `seat_actor`, `walk_actor`, le labo d'animation, les compositions, les services de médias, la file
d'exports...), six exemples complets, des règles de qualité, les limites connues et les émotes.
