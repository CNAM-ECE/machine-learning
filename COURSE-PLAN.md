# Fiche pédagogique — Python et apprentissage automatique

## Identification du cours

| Champ | Valeur |
|---|---|
| Intitulé | Python pour l'analyse de données et l'apprentissage automatique |
| Niveau / diplôme | À définir par l'établissement |
| Semestre / année universitaire | À renseigner |
| Responsable pédagogique | À renseigner |
| Volume horaire proposé | 12 séances × 3 h = 36 h de présence (33 h d'enseignement + 3 h de pause) |
| Répartition par séance | 1 h 30 CM + 15 min de pause + 1 h 15 TD |
| ECTS | À valider selon la maquette de formation |
| Prérequis | Notions de base en mathématiques; aucune pratique préalable de Python requise |

## Description

Le cours conduit l'étudiant de la programmation Python à une première démarche
complète d'analyse et de modélisation de données. Les CM présentent les concepts,
les hypothèses et les limites des méthodes. Les TD proposent une mise en pratique
guidée à partir des notebooks de la série vidéo *Python spécial Machine
Learning* (MachineLearnia), complétés par des questions d'interprétation, de
validation et de reproductibilité.

## Acquis d'apprentissage visés

À l'issue du cours, l'étudiant sera capable de :

1. écrire et tester des fonctions Python en mobilisant les structures de contrôle,
   les collections, les modules et les objets;
2. manipuler des tableaux NumPy et des tables Pandas pour inspecter, transformer
   et résumer un jeu de données;
3. choisir une visualisation adaptée et justifier l'interprétation qu'il en tire;
4. construire une chaîne de prétraitement et entraîner un modèle supervisé ou
   non supervisé avec scikit-learn;
5. évaluer une méthode à l'aide d'une validation adaptée, repérer les risques de
   fuite de données et communiquer les limites d'une analyse reproductible.

## Progression pédagogique

| Séance | Concepts du CM | Activité / production attendue en TD | Ressources principales |
|---|---|---|---|
| 1 | Variables, types, expressions, fonctions | Tracer des valeurs et tester une fonction | 02 - Variables et Fonctions |
| 2 | Conditions, boucles, fonctions natives | Décrire un algorithme, vérifier cas limites | 03 - Structures de Contrôles; 07 - Built-in Functions |
| 3 | Listes, tuples, dictionnaires, compréhensions | Transformer et filtrer des collections | 04 - Structures de données; 05 - Dictionnaires; 06 - List Comprehension |
| 4 | Modules, classes, attributs et méthodes | Modéliser une entité et organiser du code | 08 - Modules de Bases; 09 - Programmation Orientée Objet |
| 5 | ndarray, forme, indexation, slicing, masques | Sélectionner des observations et des variables | 10 - Numpy; 11 - Numpy Indexing/Slicing |
| 6 | Opérations vectorisées, statistiques, broadcasting, SciPy | Comparer une opération vectorisée et une boucle; interpréter des statistiques | 12 - Numpy Maths et Statistiques; 13 - Broadcasting; 16 - Scipy |
| 7 | Cycle de vie d'une figure, axes, encodages visuels | Produire et annoter un graphique défendable | 14 - Matplotlib; 15 - Top Graphiques |
| 8 | DataFrames, nettoyage, valeurs manquantes, EDA | Rédiger un diagnostic descriptif d'un jeu de données | 17 - Pandas; 27 - Exploratory Data Analysis |
| 9 | Index temporel, rééchantillonnage, agrégats, distributions | Comparer des séries et discuter les échelles | 18 - Pandas et Séries Temporelles; 19 - Seaborn |
| 10 | Modèle, cible, caractéristiques, régression, classification | Définir une référence et interpréter une première métrique | 20 - Sklearn |
| 11 | Séparation, validation croisée, prétraitement, sélection | Concevoir une évaluation sans fuite de données | 21 - Model Selection; 22 - Pre-processing; 23 - Feature Selection |
| 12 | Clustering, réduction de dimension, ensembles, synthèse | Comparer des modèles et présenter une analyse reproductible | 24 - Apprentissage Non-supervisé; 25 - Ensemble Learning; 29 - Modelisation |

## Méthodes pédagogiques

- **CM :** exposés courts, exemples calculés, schémas et questions de vérification.
- **TD :** résolution guidée, exécution et adaptation de notebooks, interprétation
  des résultats, discussion des hypothèses et des erreurs possibles.
- **Travail personnel :** reprise des cellules non terminées et préparation
  d'une courte synthèse à partir des résultats du TD.

## Évaluation

Les modalités, pondérations, règles de seconde session et critères de notation
ne sont pas fixés dans ce dépôt. Ils doivent être définis conformément à la
maquette et aux règles de l'établissement. Une grille de critères recommandée
peut couvrir la correction du code, la justification des choix, l'interprétation
des résultats, la qualité de l'évaluation et la reproductibilité.

## Références et ressources

- [Série vidéo Python spécial Machine Learning — MachineLearnia](https://www.youtube.com/playlist?list=PLO_fdPEVlfKqMDNmCFzQISI2H_nJcEDJq)
- [Documentation Python](https://docs.python.org/3/)
- [Tutoriel NumPy](https://numpy.org/doc/stable/user/quickstart.html)
- [Guide utilisateur Pandas](https://pandas.pydata.org/docs/user_guide/)
- [Guide utilisateur scikit-learn](https://scikit-learn.org/stable/user_guide.html)

Les supports de TD de ce dépôt s'appuient sur les notebooks de la série vidéo
citée ci-dessus. Les diapositives et consignes de cours ajoutent une progression
pédagogique et des activités d'interprétation; elles ne remplacent pas les
ressources originales.
