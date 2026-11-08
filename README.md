# Manic Minelayers

Projet Python du jeu **Manic Minelayers** (© Frank Truelove, 2000), jouable avec plusieurs intelligences artificielles et une interface graphique avec Pygame.

## Règles du jeu

- Le plateau fait 5 lignes et 10 colonnes.
- Chaque joueur déplace son pion comme un cavalier aux échecs.
- Chaque case quittée devient une case marquée et ne peut plus être utilisée.
- Un joueur gagne lorsqu'il bloque son adversaire.
- Si les deux joueurs sont bloqués, la partie est nulle.

## Installation

Python 3.10 ou supérieur est nécessaire.

Installer Pygame :

```bash
pip install pygame
```

## Commande de lancement
`python main.py`  Partie graphique : humain contre MCTS
`python concours.py`  Lance un concours entre les différentes IA
