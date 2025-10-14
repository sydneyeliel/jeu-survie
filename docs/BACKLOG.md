# Backlog du projet - Island Survival

## MVP - Version 1 (Priorité HAUTE - Semaines 1-4)

### Carte et environnement de base

- [ ] La carte doit comporter de la terre pour permettre les déplacements
- [ ] La carte doit afficher la mer/lac pour identifier les zones d'eau
- [ ] Des arbres doivent être répartis sur la carte
- [ ] L'herbe doit être visible pour distinguer les différentes zones

### Personnage et déplacements

- [ ] Le personnage peut être contrôlé avec les touches directionnelles
- [ ] Le système de collision empêche de traverser l'eau et les arbres
- [ ] Un sprite représente le personnage (ou rectangle temporaire en V1)

### Système de survie basique

- [ ] L'interface affiche une barre de santé
- [ ] Une jauge de faim diminue progressivement avec le temps
- [ ] Le jeu se termine (game over) si la jauge de faim atteint 0

### Actions essentielles

- [ ] Le personnage peut pêcher du poisson au bord de l'eau
- [ ] Manger le poisson pêché restaure la jauge de faim

---

## Version 2 - Craft et Ressources (Priorité MOYENNE - Semaines 5-6)

### Système de feu

- [ ] Le personnage peut allumer un feu de camp
- [ ] Faire cuire le poisson au feu augmente sa valeur nutritive
- [ ] Un sprite représente le feu de camp

### Collecte de bois

- [ ] Le personnage peut couper des arbres pour obtenir du bois
- [ ] Un sprite représente la hache
- [ ] L'inventaire affiche le nombre de bois collecté (l'inventure peut directement être inclu dans le jeu, sur le coté gauche de l'écran par exemple)

### Système écologique

- [ ] Le personnage peut replanter des arbres pour maintenir l'écosystème
- [ ] Un indicateur affiche la population d'écureuils (non dessinés)
- [ ] Un indicateur affiche la population d'oiseaux (non dessinés)
- [ ] Un indicateur affiche la population de singes (non dessinés)
- [ ] La population animale diminue quand trop d'arbres sont détruits
- [ ] Une barre d'écologie diminue en cas de destruction excessive d'habitats
- [ ] Une barre d'écologie augmente quand le personnage replante des arbres

### Consommation responsable

- [ ] Une alerte prévient en cas de surpêche

---

## Version 3 - Dangers et Combat (Priorité MOYENNE - Semaine 7)

### Ours et IA

- [ ] Les ours se déplacent aléatoirement sur la carte
- [ ] Un ours détecte le personnage s'il entre dans son périmètre (zone de X distance)
- [ ] L'ours se déplace vers le personnage et l'attaque dans sa zone de détection
- [ ] La santé diminue quand le personnage est attaqué par un ours
- [ ] Un sprite représente l'ours

### Construction défensive

- [ ] Le personnage peut construire des remparts pour créer une base
- [ ] Les remparts bloquent les attaques des ours
- [ ] Un sprite représente les remparts

---

## Fonctionnalités optionnelles (Priorité BASSE - Semaine 8 ou après)

### Ambiance et décoration

- [ ] Des oiseaux animés volent dans le ciel pour enrichir l'ambiance
- [ ] Des roches sont dispersées sur la carte

### Exploration avancée

- [ ] Un bateau permet de pêcher plus loin en mer
- [ ] Des squelettes de dinosaures peuvent être découverts
- [ ] Des dinosaures vivants constituent une menace supplémentaire

### Animations bonus

- [ ] Des écureuils animés grimpent aux arbres
- [ ] Des singes animés se déplacent dans la forêt

---

## Sprites nécessaires par priorité

### MVP (V1)

- Personnage (ou rectangle temporaire)
- Arbres
- Eau (tiles)
- Terre/herbe (tiles)

### V2

- Feu de camp
- Hache
- Poisson

### V3

- Ours
- Remparts

### Optionnel

- Oiseaux animés
- Arbustes
- Roches
- Fleurs
- Bateau
- Dinosaure
- Squelette

---

## Éléments de la carte (par ordre de priorité)

### Essentiels (MVP)

1. Terre
2. Mer / Lac
3. Herbe
4. Arbres

### Moyennement important (V2-V3)

5. Roches
6. Feu de camp (placé par interaction)
7. Remparts (construits par interaction)

---

## Résumé des priorités

| Priorité | Version | Nombre de fonctionnalités | Délai |
|----------|---------|---------------------------|-------|
| HAUTE | MVP (V1) | 11 | Semaines 1-4 |
| MOYENNE | V2 | 14 | Semaines 5-6 |
| MOYENNE | V3 | 8 | Semaine 7 |
| BASSE | Optionnel | 10 | Semaine 8 ou après |

**Total : 43 fonctionnalités**

---

## Notes importantes

- **Ne PAS dessiner/animer** : écureuils, oiseaux (sauf optionnel), singes → juste des compteurs
- **Le système écologique** est une feature clé du projet, à ne pas négliger
- **Le MVP doit être jouable** : déplacement, survie, pêche et alimentation fonctionnels
- **Tout le reste** peut être ajouté itérativement sans casser le jeu