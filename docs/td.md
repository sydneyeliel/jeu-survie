# Diagramme de cas d'utilisation — Distributeur automatique

```mermaid
graph TD
    %% Acteurs
    Client[Client]
    Magasin[Personnel du magasin]

    %% Cas d'utilisation Distributeur
    UC1["Introduire la carte"]
    UC2["Vérifier le crédit"]
    UC3["Louer une cassette"]
    UC3a["Choisir une cassette"]
    UC4["Rendre une cassette"]
    UC4a["Débiter la carte"]
    UC5["Aller recharger la carte"]

    %% Cas d'utilisation Magasin
    UC6["Délivrer une carte"]
    UC7["Recharger une carte"]
    UC8["Gérer les comptes débiteurs"]
    UC9["Gérer les stocks"]
    UC10["Gérer les pannes"]

    %% Relations Client
    Client --> UC1
    Client --> UC2
    Client --> UC3
    Client --> UC4
    Client --> UC5

    %% Include / Extend
    UC3 --> UC3a
    UC4 --> UC4a
    UC4 -.-> UC5

    %% Relations Magasin
    Magasin --> UC6
    Magasin --> UC7
    Magasin --> UC8
    Magasin --> UC9
    Magasin --> UC10
