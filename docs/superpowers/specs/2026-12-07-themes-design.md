# Thèmes et refonte de l'écran minuteur — design

Date : 2026-12-07 · Approuvé : oui (proposition B)

## Intention

Rendre l'écran minuteur lisible et agréable, et laisser choisir une palette
(dark, light, dracula, nord, gruvbox) appliquée à tout le programme.

## Objectifs

- Un seul écran redessiné : titre + numéro de session, grands chiffres,
  barre de progression, pastilles de cycle, pied de page des raccourcis.
- `--theme <nom>` applique la palette au minuteur **et** aux écrans texte
  (`--stats`, invites). Le choix est mémorisé dans `~/.pomodoro_config.json`.
- Thème `light` pensé pour fond clair ; les autres pour fond sombre.
- Le fond du terminal n'est jamais forcé (`use_default_colors`, `-1`).

## Non-objectifs

- Pas de config en TUI, pas d'écran multiple, pas d'animation.
- Pas de thème par fichier utilisateur : liste fermée de 5.

## Contraintes

- Curses plafonne à `curses.COLORS` couleurs : conversion hex → index xterm
  au plus proche ; repli sur 8 couleurs si `COLORS < 256`.
- Rendu 24-bit conservé pour les sorties hors curses (ANSI `38;2;r;g;b`).
- Aucune nouvelle dépendance. Python 3.8+ (annotations reportées).
- Terminal étroit : tout est borné, jamais de `addstr` hors écran.

## Décisions

| Élément | Valeur |
|---|---|
| Palettes | dark, light, dracula, nord, gruvbox |
| Clés | accent, text, muted, success, warn, error |
| Config | `~/.pomodoro_config.json` → `{"theme": "dark"}` |
| Structure | conserve `pomo.py` en un fichier, tests à part |

## Approches écartées

- Palettes seules (A) : ne corrige pas l'écran vide et le cadre étroit.
- Refonte multi-écrans (C) : coût sans bénéfice pour un minuteur.

## Laissé au builder

Valeurs hex exactes, largeur du cadre, ordre des attributs curses.
