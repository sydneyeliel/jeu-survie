# Jeu de Survie 2D

##  Description

Plongez dans une aventure de survie en 2D sur une île mystérieuse. Explorez, récoltez des ressources, gérez votre santé et interagissez avec un écosystème dynamique. Pêchez, coupez des arbres, plantez des graines et cuisinez votre nourriture tout en évitant les dangers de la nature sauvage.

##  Fonctionnalités

### Gameplay
- **Exploration libre** : Déplacez-vous librement sur l'île
- **Système de ressources** : Pêche, coupe d'arbres, plantation de graines
- **Gestion de survie** : Surveillez votre santé et votre inventaire
- **Cuisine** : Allumez des feux de camp pour préparer vos poissons
- **Écosystème dynamique** : Vos actions influencent l'environnement 

### Éléments du jeu
- Ennemis avec intelligence artificielle (porcs-épics)
- Zones de pêche multiples
- Arbres exploitables
- Interface utilisateur intuitive avec barres de vie
- Système audio immersif (musique et effets sonores)

##  Installation

### Prérequis
- Python 3.7 ou supérieur
- Git

### Étapes d'installation

1. **Cloner le dépôt**
```bash
git clone git@gitlab.univ-lr.fr:projets-l2-2025/simson/jeu-survie.git

```

1. **Créer un environnement virtuel** 
```bash
# Linux / macOS
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Lancer le jeu**
```bash
python src/main.py
```

##  Contrôles

| Action | Touche |
|--------|--------|
| Déplacement | Flèches directionnelles |
| Pêcher | F (près de l'eau) |
| Planter une graine | S |
| Manger un poisson cuit | E |
| Ajouter du bois au feu | Y |
| Ajouter un poisson au feu | V |
| Pause | ESC |


##  Structure du projet
```
jeu-survie/
├── src/
│   ├── core/          # Logique principale et classe Game
│   ├── entities/      # Joueur et ennemis
│   ├── systems/       # Systèmes de pêche, coupe d'arbres, etc.
│   ├── managers/      # Gestion des ressources et de l'écologie
│   └── ui/            # Interface utilisateur et HUD
├── assets/            # Ressources graphiques et sonores
    ├── images/
    ├── sprites/
    └── sounds/

```

##  Contribuer

Les contributions sont les bienvenues ! Voici comment participer :

1. Créez une branche pour votre fonctionnalité
```bash
git checkout -b feature/nom-de-la-fonctionnalite
```

2. Effectuez vos modifications avec des commits clairs et descriptifs

3. Ouvrez une Merge Request vers la branche `main` ou `dev`

4. Respectez la structure et le style de code existant

##  Signaler un problème

Pour signaler un bug ou proposer une amélioration, utilisez le [tracker GitLab](https://gitlab.univ-lr.fr/projets-l2-2025/simson/jeu-survie/-/issues) du projet.

##  Feuille de route

- [ ] Nouveaux types d'ennemis et interactions avancées
- [ ] Système de quêtes et objectifs
- [ ] Génération procédurale d'ennemis améliorée
- [ ] Zones supplémentaires et nouvelles ressources
- [ ] Amélioration de l'interface utilisateur
- [ ] Système de sauvegarde

##  Auteurs

- **Abdelrazikh** 
- **Bouchet** 
- **Syed** 
- **Sydney** 
- **Zaef** 

Les contributions externes via Merge Requests sont encouragées !

##  Licence

Ce projet est open source. Les détails de licence seront ajoutés prochainement dans un fichier `LICENSE`.

##  Statut

**Version actuelle** : MVP (Minimum Viable Product)

Le jeu est en développement actif. Certaines fonctionnalités peuvent être incomplètes et des bugs peuvent subsister. Vos retours sont précieux pour améliorer le projet !

---

*Bon courage sur l'île, survivant ! 