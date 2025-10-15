# Compte-rendu TP2 - Island Survival

**Équipe :** Simpson

---

## 1. Descriptif du projet

Notre jeu est un jeu de survie en 2D où le joueur incarne un personnage échoué sur une île déserte. Le but est de survivre en gérant sa faim, en pêchant du poisson, et en évitant les dangers de l'île.

Le jeu intègre une dimension écologique : les actions du joueur impactent directement l'écosystème de l'île. Couper trop d'arbres sans les replanter diminue la population animale (écureuils, oiseaux, singes), ce qui est représenté par une barre d'écologie.

Le gameplay mélange survie, gestion de ressources et sensibilisation à l'environnement. Le joueur doit trouver un équilibre entre sa propre survie et la préservation de l'île.

---

## 2. Technologies utilisées

**Langage et environnement :**
- **Python** (langage de programmation)
- **PyGame** (moteur graphique principal)
- **pytmx** (permet de charger les cartes créées avec Tiled)
- **pyscroll** (gère le scrolling de la caméra qui suit le personnage)

**Outils de développement :**

- **Tiled** (éditeur de cartes 2D)
- **Gitlab**(pour la gestion de version)

---

## 3. Backlog et MVP

Le détail complet se trouve dans les fichiers séparés :

- **Backlog complet** : voir `BACKLOG.md` (toutes les fonctionnalités prévues sur 8 semaines)
- **Description du MVP** : voir `MVP.md` (version 1 jouable en 4 semaines)

**Résumé du MVP :**
- Carte avec terre, eau, arbres, herbe
- Personnage qui se déplace
- Système de survie avec jauge de faim
- Pêche et alimentation
- Game Over si la faim atteint 0

---

## 4. Répartition des tâches - Semaine 1

| Membre | Tâches |
|--------|--------|
| [Nom 1] | - Setup du projet Git (README, .gitignore, structure)<br>- Création des issues<br>- Mise en place du tableau de bord<br>- Rédaction des documents (ce compte-rendu) |
| [Nom 2] | - Création de la classe World/Map<br>- Génération de la carte (tiles : terre, eau, herbe)<br>- Placement des arbres<br>- Système de collision avec les obstacles |
| [Nom 3] | - Création de la classe Player<br>- Système de déplacement (touches directionnelles)<br>- Gestion des entrées clavier<br>- Intégration des collisions |
| [Nom 4] | - Création de la classe UI<br>- Affichage des jauges (santé, faim)<br>- Système de diminution progressive de la faim<br>- Écran de Game Over<br>- Inventaire basique |
| [Nom 5] | - Recherche/création des sprites (personnage, arbres, eau, terre)<br>- Maquette de l'interface sur Figma/Penpot<br>- Palette de couleurs<br>- Documentation des assets |


**Objectif de la semaine :** Avoir les fondations du jeu avec un personnage qui se déplace sur une carte.

---


## 5. Communication

**Moyen principal :** [Instagram]

---

## 6. Planning global (8 semaines)

| Période | Objectifs |
|---------|-----------|
| Semaines 1-4 | MVP : Carte + Personnage + Survie + Pêche/Alimentation |
| Semaines 5-6 | V2 : Feu, cuisson, coupe d'arbres, système écologique |
| Semaine 7 | V3 : IA des ours, combat, remparts |
| Semaine 8 | Polish, fonctionnalités optionnelles si temps, préparation présentation |

---
