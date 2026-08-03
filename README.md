# Learn to Slither

Un jeu Snake écrit en Python avec le module `turtle` pour l'affichage.

## Prérequis

- Python 3

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Lancer le jeu

```bash
python3 main.py
```

## Contrôles

- `Flèche Haut` : déplacer le serpent vers le haut
- `Flèche Bas` : déplacer le serpent vers le bas
- `Flèche Gauche` : déplacer le serpent vers la gauche
- `Flèche Droite` : déplacer le serpent vers la droite

## Structure du projet

- [main.py](main.py) : boucle principale du jeu et affichage
- [define.py](define.py) : classes `Screen` et `Head`
- [movement.py](movement.py) : logique de déplacement du serpent
- [image/](image/) : images utilisées dans le jeu
