# 🔪 Le Pendu (Thème Nature & Aventure)

**Un classique de la programmation en Python console.**

[![Version](https://img.shields.io/badge/Version-1.0-4db6ac)]() 
[![Catégorie](https://img.shields.io/badge/Th%C3%A8me-Logique%20%7C%20Nature-607d8b)]()
[![Technologies](https://img.shields.io/badge/Tech-Python%203-333333)]()
[![License](https://img.shields.io/badge/License-MIT-4fa3d1.svg)](https://opensource.org/licenses/MIT)

---

## 🎯 Aperçu du Projet

Ce projet est une implémentation simple mais complète du jeu **"Le Pendu"**, exécutable entièrement en ligne de commande (console).

* **Objectif :** Deviner un mot caché (sur le thème Nature & Aventure) en proposant des lettres, avant d'atteindre le nombre maximal d'erreurs (7).
* **Techniques Clés :** Idéal pour pratiquer la manipulation des **chaînes de caractères**, des **ensembles (`set`)** pour suivre les lettres uniques, et la gestion des **boucles (`while`)**.



---

## 🛠️ Technologies & Logique

Ce jeu ne requiert que les modules de base de Python.

| Élément | Rôle Principal |
| :--- | :--- |
| **Python 3** | Le cœur du jeu : gestion des entrées/sorties et de toute la logique (victoire, défaite, erreurs). |
| **Module `random`** | Utilisé pour la sélection aléatoire du mot à deviner dans la liste. |
| **`Set` de lettres** | Permet de stocker et vérifier rapidement si une lettre a déjà été proposée. |

### Liste de mots utilisée

```python
MOTS_A_DEVINER = [
    "MONTAGNE", "FORET", "RIVIERE", "VOYAGE", "BIVOUAC", 
    "EXPLORATEUR", "CANOE", "SENTIER", "CAMPING", "DESERT"
]
