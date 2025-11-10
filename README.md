# Ma_Calculatrice
# Calculatrice Python avec Interface Tkinter

Une calculatrice simple et élégante développée en Python avec une interface graphique Tkinter au design moderne (thème sombre) et une interface en ligne de commande.

## 🎯 Fonctionnalités

- Interface graphique intuitive avec thème sombre
- Interface en ligne de commande (CLI) pour utilisation rapide
- Opérations arithmétiques de base : addition, soustraction, multiplication, division
- Support du clavier physique et virtuel (mode GUI)
- Gestion des nombres décimaux
- Gestion des erreurs (division par zéro, erreurs de saisie)
- Design responsive et moderne
- Architecture modulaire (séparation UI/logique)

## 🛠️ Technologies utilisées

- Python 3.x
- Tkinter (interface graphique)
- Architecture modulaire (séparation UI/logique)

## 🚀 Installation et utilisation
```bash
# Cloner le repository
git clone https://github.com/ton-username/calculatrice-python.git

# Accéder au dossier
cd calculatrice-python

# Lancer l'interface graphique
python ui_tk.py

# OU lancer l'interface en ligne de commande
python cli.py
```

## ⌨️ Raccourcis clavier (mode GUI)

- **0-9** : Saisir des chiffres
- **+, -, *, /** : Opérateurs arithmétiques
- **.** : Point décimal
- **Entrée** : Calculer le résultat
- **Echap** : Effacer l'affichage
- **Backspace** : Supprimer le dernier caractère

## 📁 Structure du projet
```
calculatrice-python/
├── core.py           # Logique de calcul (moteur)
├── ui_tk.py          # Interface graphique (Tkinter)
├── cli.py            # Interface en ligne de commande
└── README.md         # Documentation
```

## 💡 Exemples d'utilisation

### Mode CLI
```bash
$ python cli.py
Opérateur (+ - * /) : +
Entrez un nombre : 15
Entrez un second : 27
15 + 27 = 42
```

### Mode GUI
Lance simplement `python ui_tk.py` et utilise la calculatrice avec la souris ou le clavier.

## 📝 Licence

Projet personnel - Libre d'utilisation
