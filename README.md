# Just Replay resources

Resources for [Just Replay](https://www.curseforge.com/minecraft/mc-mods/just-replay): the Agent Skill that lets an AI assistant make
films with the mod, and ready emotes for your actors. A skill is a folder of instructions that teaches an AI assistant how
to use a mod.

[Français](#ressources-just-replay-français)

## Skills

| Skill | What it does | Made for | Download |
|---|---|---|---|
| [just-replay](skills/just-replay) | Makes films and pictures from your replays: cameras, actors, lights, titles, music, photos and exports. Also helps set the mod up, and picks a video format that fits your screen | Just Replay 1.4.6 | [just-replay.zip](https://github.com/laforetbrut/just-replay-resources/raw/main/downloads/just-replay.zip) |

The skill follows the version of the mod: with another version, some tools may be missing or work differently.

### What is new in this version

- Updated for Just Replay 1.4.6: 148 tools (35 more than for 1.4.0), the new settings, camelCase argument names.
- Six complete examples, from the simplest to the richest: a shot around the player with a title, a dialogue in shot
  and reverse shot with voices and subtitles, a fight with slow motion and bullet time, a posed photo, a music clip, a
  vertical thumbnail. Each lists its calls, its checks and the result to expect.
- Quality rules for cleaner films: no camera in a block or an actor, durations that fit, safe defaults, checks before
  every export, a light session.
- 222 ready emotes (talk, listen, react, sit, fish, fight, fall, celebrate), with a guide to load and play them.

## Installation

1. Install the skill in your assistant:
   - **Claude Code**: unzip the file and put the `just-replay` folder in `~/.claude/skills/`, then restart Claude Code.
   - **Claude Desktop**: upload the zip in **Settings > Capabilities > Skills**. Code execution must be on.
   - **Codex**: unzip the file and put the `just-replay` folder in `~/.agents/skills/`, then restart Codex.
   - **Another assistant**: see the [README of the skill](skills/just-replay/README.md).
2. In Minecraft, open the settings of Just Replay and switch on **Start the MCP server**. An **MCP** badge appears in the
   top left corner.
3. Connect your assistant to the game on the same computer:
   [how to connect](skills/just-replay/references/connect.md).

Keep the game open, then ask for what you want: "Open my last replay and make a 5 second shot around my character, with
a title."

Never share the token found in `config/justreplay-client.json`.

## Emotes

The skill folder holds 222 emotes in `skills/just-replay/emotes/`. Copy the ones you want into the `justreplay/emotes/`
folder of your game directory: they show up at once in the emote list of every actor, and an assistant plays them with
`CUSTOM_EMOTE` (see [the guide](skills/just-replay/references/emotes.md)). Known problem: the arms of some emotes cross
the head; the guide lists them, a fix is on its way.

## Help

A bug, a question or an idea? [Come and tell us on Discord](https://discord.gg/xjF8Rtzyd4).

## License

All rights reserved. You may copy the skills and use them, unchanged, with an assistant. See [LICENSE](LICENSE).

## Credits

Author: vyrriox

---

# Ressources Just Replay (Français)

Des ressources pour [Just Replay](https://www.curseforge.com/minecraft/mc-mods/just-replay) : la skill qui permet à un
assistant IA de faire des films avec le mod, et des émotes prêtes pour tes acteurs. Une skill est un dossier de consignes
qui apprend à un assistant IA à se servir d'un mod.

## Skills disponibles

| Skill | Ce qu'elle fait | Prévue pour | Téléchargement |
|---|---|---|---|
| [just-replay](skills/just-replay) | Fait des films et des images à partir de tes replays : caméras, acteurs, lumières, titres, musique, photos et exports. Aide aussi à configurer le mod, et choisit un format vidéo adapté à ton écran | Just Replay 1.4.6 | [just-replay.zip](https://github.com/laforetbrut/just-replay-resources/raw/main/downloads/just-replay.zip) |

La skill suit la version du mod : avec une autre version, certains outils peuvent manquer ou marcher autrement.

### Ce qui change dans cette version

- Mise à jour pour Just Replay 1.4.6 : 148 outils (35 de plus qu'en 1.4.0), les nouveaux réglages, les arguments en camelCase.
- Six exemples complets, du plus simple au plus riche : un plan autour du joueur avec un titre, un dialogue en champ /
  contre-champ avec voix et sous-titres, un combat avec ralenti et bullet time, une photo posée, un clip musical, une
  miniature verticale. Chacun donne ses appels, ses vérifications et le résultat attendu.
- Des règles de qualité pour des films plus propres : jamais de caméra dans un bloc ou un acteur, des durées qui
  tiennent, des réglages sûrs, des vérifications avant chaque export, une séance légère.
- 222 émotes prêtes (parler, écouter, réagir, s'asseoir, pêcher, se battre, tomber, faire la fête), avec un guide pour
  les charger et les jouer.

## Installation de la skill

1. Installe la skill dans ton assistant :
   - **Claude Code** : dézippe le fichier et mets le dossier `just-replay` dans `~/.claude/skills/`, puis redémarre
     Claude Code.
   - **Claude Desktop** : importe le zip dans **Settings > Capabilities > Skills**. L'exécution de code doit être
     activée.
   - **Codex** : dézippe le fichier et mets le dossier `just-replay` dans `~/.agents/skills/`, puis redémarre Codex.
   - **Un autre assistant** : voir le [README de la skill](skills/just-replay/README.md).
2. Dans Minecraft, ouvre les réglages de Just Replay et active **Démarrer le serveur MCP**. Un badge **MCP** s'affiche
   en haut à gauche.
3. Connecte ton assistant au jeu sur le même ordinateur :
   [comment le connecter](skills/just-replay/references/connect.md).

Laisse le jeu ouvert, puis demande ce que tu veux : « Ouvre mon dernier replay et fais un plan de 5 secondes autour de
mon personnage, avec un titre. »

Ne partage jamais le jeton qui se trouve dans `config/justreplay-client.json`.

## Émotes

Le dossier de la skill contient 222 émotes dans `skills/just-replay/emotes/`. Copie celles que tu veux dans le dossier
`justreplay/emotes/` du dossier de ton jeu : elles apparaissent aussitôt dans la liste des émotes de chaque acteur, et un
assistant les joue avec `CUSTOM_EMOTE` (voir [le guide](skills/just-replay/references/emotes.md)). Problème connu : les
bras de certaines émotes traversent la tête ; le guide les liste, un correctif est prévu.

## Aide

Un bug, une question ou une idée ? [Viens nous le dire sur Discord](https://discord.gg/xjF8Rtzyd4).

## Licence

Tous droits réservés. Tu peux copier les skills et les utiliser, sans modification, avec un assistant. Voir
[LICENSE](LICENSE).

## Crédits

Auteur : vyrriox
