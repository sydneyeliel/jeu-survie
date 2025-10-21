```mermaid
classDiagram
    class Jeu {
        - Carte carte
        - Joueur joueur
        - list~Animal~ animaux
        - list~ObjetInteractif~ objets_interactifs
        - Environnement environnement
        - int tour
        - bool en_cours
        + demarrer()
        + boucle_principale()
        + verifier_conditions_fin()
        + afficher_interface()
    }

    class Joueur {
        - str nom
        - int x
        - int y
        - int sante
        - int faim
        - dict inventaire
        - str direction
        - sprite
        + deplacer(direction)
        + manger(objet)
        + pecher()
        + couper_arbre()
        + allumer_feu()
        + construire_rempart()
        + replanter_arbre()
        + est_vivant()
    }

    class Carte {
        - int largeur
        - int hauteur
        - grille
        - list~Ressource~ objets
        - list~Animal~ animaux
        + generer_carte()
        + afficher()
        + collision(x, y)
        + placer_objet(objet)
    }

    class Ressource {
        - str type
        - int quantite
        - tuple position
        + recolter()
        + regenerer()
    }

    class Animal {
        - str type
        - tuple position
        - str etat
        - int population
        + deplacer_aleatoirement()
        + detecter_joueur(joueur)
        + attaquer(joueur)
        + fuir()
    }

    class ObjetInteractif {
        - str nom
        - tuple position
        - sprite
        + afficher()
    }

    class Feu {
        + faire_cuire(poisson)
    }

    class Rempart {
        + bloquer_ours(ours)
    }

    class Environnement {
        - int barre_ecologie
        - int population_ecureuils
        - int population_oiseaux
        - int population_singes
        - int niveau_deforestation
        + mettre_a_jour()
        + alerte_surpêche()
        + bonus_replantation()
    }

    Jeu --> Carte
    Jeu --> Joueur
    Jeu --> Animal
    Jeu --> ObjetInteractif
    Jeu --> Environnement
    Carte --> Ressource
    Carte --> Animal
    ObjetInteractif <|-- Feu
    ObjetInteractif <|-- Rempart
    Joueur --> Ressource : "récolte"
    Joueur --> Environnement : "impact écologique"
    Animal --> Joueur : "attaque/détection"
    ObjetInteractif --> Carte


