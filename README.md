*This project has been created as part of the 42 curriculum by thbeil & ffeder*

---

# DESCRIPTION

Amazing est un projet collaboratif de 42 dont l’objectif est de générer un labyrinthe, d’en trouver la solution, et de proposer une interface permettant de l’afficher et de le manipuler.

Le programme fonctionne comme une application interactive : l’utilisateur peut changer les couleurs, afficher ou masquer le chemin solution et générer un nouveau labyrinthe.

---

## Project Overview

Le cœur du projet repose sur la communication entre les différents modules du programme.

- Le parsing récupère et valide les données issues du fichier `config.txt`
- Le générateur construit le labyrinthe
- Le solver calcule le chemin optimal
- Le display permet l’interaction utilisateur

Pour la génération, nous avons utilisé l’algorithme DFS (Depth-First Search).  
Pour la résolution, nous avons utilisé BFS (Breadth-First Search).

Le projet a été divisé en deux parties :
- thbeil : génération du labyrinthe
- ffeder : parsing et validation des données

---

## DFS Algo

L’algorithme DFS (Depth-First Search) explore le labyrinthe en profondeur en visitant chaque cellule une seule fois.

À chaque déplacement :
- il ouvre un mur entre la cellule courante et la suivante
- il marque les cellules déjà visitées
- il évite de revenir en arrière

Une fois toutes les cellules visitées, le labyrinthe est entièrement généré et garantit une structure cohérente.

---

## BFS Algo

L’algorithme BFS (Breadth-First Search) explore le labyrinthe par niveaux afin de trouver le plus court chemin entre l’entrée et la sortie.

Il utilise une file (queue) pour :
- explorer tous les chemins possibles
- mémoriser les embranchements
- reconstruire le chemin optimal une fois la sortie atteinte

---

## Parsing

Le parsing est divisé en 3 parties :

1. Lecture et validation du fichier `config.txt`
2. Interface avec le générateur
3. Gestion des erreurs

---

### get_config

Ce module récupère les données du fichier `config.txt` (width, height, entry, exit, seed, perfect, output_file).

Il :
- valide le format des données
- convertit les valeurs en dictionnaire
- transmet les données au générateur
- stoppe le programme en cas d’erreur

---

### menu

Le menu est affiché dans le terminal et fonctionne en boucle.

Il permet les actions suivantes :
- `C` : changer la couleur
- `ENTER` : générer un nouveau labyrinthe
- `E` : afficher l’entrée et la sortie
- `Q` : quitter le programme

Toute autre touche est ignorée.

---

## Error Handling

Types d’erreurs gérées :

- `InputError` : erreur de saisie utilisateur
- `ValueError` : valeur invalide (type, plage, etc.)
- `FormatError` : format incorrect dans le fichier config
- `FileNotFoundError` : fichier introuvable

---

# INSTRUCTIONS

## Installation & Exécution

### 1. Lancer le programme
# INSTRUCTIONS

- `make run` : lance le programme principal avec le fichier de configuration par défaut  
- `make lint` : vérifie le code (flake8 pour le style, mypy pour le typage)  
- `make clean` : supprime les fichiers de cache Python (__pycache__)  
- `make fclean` : nettoyage complet du projet (cache + fichiers générés)  
- `make re` : nettoie le projet puis relance le programme

# RESOURCES
- https://en.wikipedia.org/wiki/Box-drawing_characters
- https://www.baeldung.com/cs/maze-generation
- https://vastlywise.com/Maze-Solver
- https://stackoverflow.com/questions/287871/how-do-i-print-colored-text-to-the-terminal
- https://devguide.python.org/getting-started/setup-building/

