# Fondamentaux de l'apprentissage automatique
[← Retour à l'accueil](../README.md)

Support de cours universitaire (cours magistral, travaux dirigés et notes) : un parcours progressif de Python pour l'analyse de données et l'apprentissage automatique. Il prépare au parcours [Deep Learning](../deep-learning/README.md).

## Structure

```text
├── lecture/
│   ├── COURSE-PLAN.md               # Fiche pédagogique et progression
│   ├── diagrams/                    # Sources des diagrammes du CM
│   └── slides/                      # Diapositives Beamer et thème CNAM
├── notes/                           # Notes théoriques détaillées
└── td/
    ├── HOW-TO.md                    # Guide d'utilisation et de compilation
    ├── README.md                    # Index des séances
    ├── slides/                      # Présentation complète et générateur
    └── tdNN-*/dataset/              # Jeux de données placés près de leur TD
```

Les jeux de données locaux sont placés dans un dossier `dataset/` à
l'intérieur de la séance qui les utilise. Aucun dossier partagé n'est requis :

- `td/td06-calcul-statistiques/dataset/bacteria.png`
- `td/td08-pandas-exploration/dataset/titanic3.xls`
- `td/td09-series-temporelles/dataset/btc-eur.csv`
- `td/td09-series-temporelles/dataset/eth-eur.csv`
- `td/td11-validation-pretraitement/dataset/dataset.csv`
- `td/td11-validation-pretraitement/dataset/dataset.xlsx`

## Parcours étudiant
Chaque dossier de séance contient le notebook de code et les diapositives du TD, ainsi que les notebooks sources associés à cette séance.
| Séance | Cours magistral (CM) | Activité de TD | Présentation PowerPoint | Code du TD |
|---|---|---|---|---|
| 1 | Environnement Python, variables, types et fonctions | Tracer un programme et tester des fonctions | [TD01](td/td01-variables-fonctions/TD01-slides.pptx) | [TD01](td/td01-variables-fonctions/TD01-code.ipynb) |
| 2 | Conditions, boucles et fonctions natives | Écrire et vérifier un algorithme | [TD02](td/td02-conditions-boucles/TD02-slides.pptx) | [TD02](td/td02-conditions-boucles/TD02-code.ipynb) |
| 3 | Séquences, dictionnaires et compréhensions | Transformer une collection de données | [TD03](td/td03-collections/TD03-slides.pptx) | [TD03](td/td03-collections/TD03-code.ipynb) |
| 4 | Modules, programmation orientée objet et réutilisation | Modéliser un objet et structurer un programme | [TD04](td/td04-modules-objets/TD04-slides.pptx) | [TD04](td/td04-modules-objets/TD04-code.ipynb) |
| 5 | Tableaux NumPy, indexation et masques | Explorer et filtrer un tableau | [TD05](td/td05-numpy-indexation/TD05-slides.pptx) | [TD05](td/td05-numpy-indexation/TD05-code.ipynb) |
| 6 | Statistiques, algèbre linéaire et broadcasting | Calculer et interpréter des résumés numériques | [TD06](td/td06-calcul-statistiques/TD06-slides.pptx) | [TD06](td/td06-calcul-statistiques/TD06-code.ipynb) |
| 7 | Visualisation avec Matplotlib | Construire, annoter et critiquer un graphique | [TD07](td/td07-visualisation/TD07-slides.pptx) | [TD07](td/td07-visualisation/TD07-code.ipynb) |
| 8 | DataFrames, nettoyage et analyse exploratoire | Diagnostiquer les valeurs manquantes et les distributions | [TD08](td/td08-pandas-exploration/TD08-slides.pptx) | [TD08](td/td08-pandas-exploration/TD08-code.ipynb) |
| 9 | Séries temporelles et visualisation statistique | Comparer des tendances et distributions | [TD09](td/td09-series-temporelles/TD09-slides.pptx) | [TD09](td/td09-series-temporelles/TD09-code.ipynb) |
| 10 | Apprentissage supervisé : régression et classification | Établir une référence et entraîner un premier modèle | [TD10](td/td10-apprentissage-supervise/TD10-slides.pptx) | [TD10](td/td10-apprentissage-supervise/TD10-code.ipynb) |
| 11 | Prétraitement, validation et sélection de variables | Construire une évaluation sans fuite de données | [TD11](td/td11-validation-pretraitement/TD11-slides.pptx) | [TD11](td/td11-validation-pretraitement/TD11-code.ipynb) |
| 12 | Apprentissage non supervisé, ensembles et synthèse | Comparer des approches et présenter une analyse reproductible | [TD12](td/td12-apprentissage-non-supervise/TD12-slides.pptx) | [TD12](td/td12-apprentissage-non-supervise/TD12-code.ipynb) |

Les notebooks de préparation corrigée et les extensions sont disponibles ici :
[prétraitement corrigé](td/td11-validation-pretraitement/28%20-%20Pr%C3%A9traitement%20de%20donn%C3%A9es%20%28Corrig%C3%A9%29.ipynb),
[pipelines composites](td/td12-apprentissage-non-supervise/Bonus%20-%20Pipelines%20Composites.ipynb) et
[imputation scikit-learn](td/td12-apprentissage-non-supervise/Bonus%20-%20Sklearn%20Imputers.ipynb).

## Organisation d'une séance

Chaque séance est prévue sur **3 heures** : 1 h 30 de CM, 15 minutes de pause et 1 h 15 de TD. Le CM expose les concepts et leurs limites; le TD les met en pratique dans les notebooks issus de la série vidéo. La présentation de TD fournit les consignes, les étapes de raisonnement et des espaces de prise de notes.

| Ressource | Contenu |
|---|---|
| [Plan de cours](lecture/COURSE-PLAN.md) | Objectifs, acquis d'apprentissage, prérequis, progression et évaluation à valider |
| [Cours magistral LaTeX](lecture/slides/course-lectures.tex) | Diapositives Beamer des 12 séances (thème [`beamerthemeCNAM.sty`](lecture/slides/beamerthemeCNAM.sty)) |
| [Notes théoriques](notes/README.md) | Démonstrations et compléments détaillés |
| [Diagramme draw.io](lecture/diagrams/python-data-workflow.drawio) | Chaîne de traitement des données, source modifiable |
| [Index des TD](td/README.md) | Pour chaque séance : présentation PowerPoint et notebook de code |
| [Présentation PowerPoint complète](td/slides/TD-Python-Machine-Learning.pptx) | Vue d'ensemble des 12 TD, notes du présentateur et transitions |
| [Générateur des supports TD](td/slides/build_td_deck.py) | Reconstruit les présentations et notebooks individuels |
| [Guide de démarrage](td/HOW-TO.md) | Colab, présentation, compilation LaTeX et attribution des icônes |

Les champs institutionnels (diplôme, semestre, ECTS, enseignant et modalités de
notation) doivent être renseignés et validés par l'équipe pédagogique avant
diffusion officielle.

## References

[1] Série Python spécial Machine Learning de MachineLearnia. https://www.youtube.com/playlist?list=PLO_fdPEVlfKqMDNmCFzQISI2H_nJcEDJq
