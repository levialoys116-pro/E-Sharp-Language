# Spécifications du Langage E#

E# est un langage de programmation moderne, conçu pour être à la fois simple pour les débutants et puissant pour les experts. Il est interprété en Python, ce qui lui permet de bénéficier de l'écosystème Python tout en offrant une syntaxe plus concise et des fonctionnalités avancées pour le développement GUI, l'IA et les jeux.

## 1. Syntaxe de Base
- **Variables** : Déclaration dynamique sans mot-clé obligatoire, ou avec `let`.
- **Fonctions** : Définies avec `func`.
- **Classes** : Définies avec `class`.
- **Commentaires** : `#` pour une ligne, `###` pour les blocs.

## 2. Structures de Contrôle
- `if`, `else`, `elif`
- `for`, `while`
- `try`, `catch` (équivalent de `except` en Python)

## 3. Système de Modules
- `import module_name`
- `from module_name import function_name`
- Accès direct aux bibliothèques Python via un pont transparent.

## 4. Fonctionnalités Spéciales
- **GUI Native** : Intégration profonde avec PyQt5 via un module `gui`.
- **IA Intégrée** : Raccourcis pour les modèles de machine learning via `ai`.
- **Performance** : Optimisation du runtime pour minimiser l'overhead de l'interpréteur.

## 5. Exemple de Code E#
```e_sharp
import gui

func main() {
    print("Hello E#!")
    window = gui.Window("Ma Super App", 800, 600)
    window.show()
}

main()
```
