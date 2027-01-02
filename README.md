# Just Replay resources

Resources for [Just Replay](https://www.curseforge.com/minecraft/mc-mods/just-replay): the Agent Skill that lets an AI assistant make
films with the mod, and ready emotes for your actors. A skill is a folder of instructions that teaches an AI assistant how
to use a mod.

[Français](#ressources-just-replay-français)

## Skills

| Skill | What it does | Made for | Download |
|---|---|---|---|
| [just-replay](skills/just-replay) | Makes films and pictures from your replays: cameras, actors, lights, titles, music, photos and exports. Also helps set the mod up, and picks a video format that fits your screen | Just Replay 1.4.8 | [just-replay.zip](https://github.com/laforetbrut/just-replay-resources/raw/main/downloads/just-replay.zip) |

The skill follows the version of the mod: with another version, some tools may be missing or work differently.

### What is new in this version

- Made for Just Replay 1.4.9: 153 tools, 98 settings. Your assistant can now hide the floating texts of a server, one by
  one or all together, and sees up to 200 entities at once instead of 50.
- Since 1.4.8 it finds the highlights of a replay by itself, checks a film with a quick preview, and says why an export
  is slow.
- The advice that worked around faults of 1.4.7 is gone: the mod fixed them (bullet time, end of the film, photo scene).
- Nine complete examples, each one played in the game (on 1.4.7) and checked in pictures: a shot around the player, a dialogue,
  a fight, a posed photo, a music clip, a vertical cover, a trailer of a build, a comic scene with expressions and one
  long shot without a cut. Each lists its calls, its checks and the result to expect.
- The workflow of a film comes first in `SKILL.md`, with a table of which file to read for which request. The 150 KB
  tool list is cut into 13 files by theme, so an assistant reads one of them instead of everything.
- A short directing guide (shot sizes, the 180 degree rule, rhythm, light, humour, vertical video) and a table of the
  errors the server really answers, with their fix.
- 371 ready emotes (talk, listen, react, sit, fish, fight, fall, celebrate), with a guide to load and play them. 115 of them
  are new: two people on a bench, sadness and goodbyes, an actor on all fours, bottles and buckets in the hand.

<p>
<img src="images/example-7-trailer-sheet.jpg" width="49%" alt="A trailer of a build: four shots">
<img src="images/example-8-comic-scene.jpg" width="49%" alt="A comic scene with expressions">
</p>
<p>
<img src="images/example-3-fight.jpg" width="62%" alt="A fight: the dodge, the hit, the fall">
<img src="images/example-6-vertical-cover.jpg" width="17%" alt="A vertical cover">
<img src="images/example-4-photo.jpg" width="19%" alt="A posed photo">
</p>

Frames rendered in the game by following the examples, with the default skins.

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

The skill folder holds 371 emotes in `skills/just-replay/emotes/`. Copy the ones you want into the `justreplay/emotes/`
folder of your game directory: they show up at once in the emote list of every actor, and an assistant plays them with
`CUSTOM_EMOTE` (see [the guide](skills/just-replay/references/emotes.md)). From Just Replay 1.4.7 on, no emote puts an arm through
the head any more; the guide says which ones were checked.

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
| [just-replay](skills/just-replay) | Fait des films et des images à partir de tes replays : caméras, acteurs, lumières, titres, musique, photos et exports. Aide aussi à configurer le mod, et choisit un format vidéo adapté à ton écran | Just Replay 1.4.8 | [just-replay.zip](https://github.com/laforetbrut/just-replay-resources/raw/main/downloads/just-replay.zip) |

La skill suit la version du mod : avec une autre version, certains outils peuvent manquer ou marcher autrement.

### Ce qui change dans cette version

- Prévue pour Just Replay 1.4.9 : 153 outils, 98 réglages. Ton assistant sait maintenant masquer les textes flottants
  d'un serveur, un par un ou tous ensemble, et voit jusqu'à 200 entités d'un coup au lieu de 50.
- Depuis la 1.4.8, il trouve seul les moments forts d'un replay, vérifie un film avec un aperçu rapide et dit pourquoi un
  export est lent.
- Les conseils qui contournaient des défauts de la 1.4.7 sont partis : le mod les a corrigés (bullet time, fin du film, scène
  photo).
- Neuf exemples complets, chacun joué dans le jeu (en 1.4.7) et vérifié en images : un plan autour du joueur, un dialogue, un
  combat, une photo posée, un clip musical, une couverture verticale, la bande-annonce d'une construction, une scène
  comique avec expressions et un plan-séquence. Chacun donne ses appels, ses vérifications et le résultat attendu.
- Le déroulé d'un film ouvre `SKILL.md`, avec un tableau « quel fichier lire pour quelle demande ». La liste des outils
  (150 Ko) est découpée en 13 fichiers par thème : l'assistant en lit un seul au lieu de tout.
- Un court guide de réalisation (valeurs de plan, règle des 180 degrés, rythme, lumière, humour, vidéo verticale) et une
  table des erreurs que le serveur répond vraiment, avec leur solution.
- 371 émotes prêtes (parler, écouter, réagir, s'asseoir, pêcher, se battre, tomber, faire la fête), avec un guide pour
  les charger et les jouer. 115 d'entre elles sont nouvelles : deux personnes sur un banc, la tristesse et les adieux, un
  acteur à quatre pattes, des bouteilles et des seaux en main.

<p>
<img src="images/example-7-trailer-sheet.jpg" width="49%" alt="Une bande-annonce de construction : quatre plans">
<img src="images/example-8-comic-scene.jpg" width="49%" alt="Une scène comique avec expressions">
</p>
<p>
<img src="images/example-3-fight.jpg" width="62%" alt="Un combat : l'esquive, le coup, la chute">
<img src="images/example-6-vertical-cover.jpg" width="17%" alt="Une couverture verticale">
<img src="images/example-4-photo.jpg" width="19%" alt="Une photo posée">
</p>

Images rendues dans le jeu en suivant les exemples, avec les skins par défaut.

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

Le dossier de la skill contient 371 émotes dans `skills/just-replay/emotes/`. Copie celles que tu veux dans le dossier
`justreplay/emotes/` du dossier de ton jeu : elles apparaissent aussitôt dans la liste des émotes de chaque acteur, et un
assistant les joue avec `CUSTOM_EMOTE` (voir [le guide](skills/just-replay/references/emotes.md)). Depuis Just Replay 1.4.7, plus aucune
émote ne passe un bras dans la tête ; le guide dit lesquelles ont été vérifiées.

## Aide

Un bug, une question ou une idée ? [Viens nous le dire sur Discord](https://discord.gg/xjF8Rtzyd4).

## Licence

Tous droits réservés. Tu peux copier les skills et les utiliser, sans modification, avec un assistant. Voir
[LICENSE](LICENSE).

## Crédits

Auteur : vyrriox
