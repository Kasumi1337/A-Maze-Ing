# Comment utiliser le générateur 

Le générateur est une classe, il suffit donc de l'importer et de l'instancier pour qu'il soit prêt à l'emploi.

## Comment instancier maze_gen

Pour instancier le labyrinthe, vous devez lui fournir certaines informations nécessaires :
    Width, height, entry, exit, seed, perfect maze ou non.

Voici un exemple d'instanciation :
    generator = MazeGenerator(width=20, height=20, entry=(0,0), exit=(19,19), perfect=true, seed=42)

Pour ensuite generer le labyrinthe vous devez utiliser:
    generator.generate()

Pour le solve:
    generate.solve()

Et pour le retranscrire en hexadecimal:
    generate.to_hex()

Une fois le labyrinthe généré, vous pouvez le résoudre à l'aide de la méthode solve(), qui renvoie la liste de toutes les coordonnées reliant l'entrée à la sortie.