# Python et apprentissage automatique

**Support de cours universitaire · Cours magistral + travaux dirigés**

Ce dépôt rassemble un parcours progressif de Python pour l'analyse de données et
l'apprentissage automatique. Les notebooks existants suivent la série
[Python spécial Machine Learning de MachineLearnia](https://www.youtube.com/playlist?list=PLO_fdPEVlfKqMDNmCFzQISI2H_nJcEDJq).
Ils servent de base aux TD; les séances les regroupent en objectifs et activités
de niveau universitaire.

## Parcours étudiant

| Séance | Cours magistral (CM) | Travail dirigé (TD) | Supports |
|---|---|---|---|
| 1 | Environnement Python, variables, types et fonctions | Tracer un programme, tester des fonctions | [Notebook 02](02%20-%20Variables%20et%20Fonctions.ipynb) |
| 2 | Conditions, boucles et fonctions natives | Écrire et vérifier un algorithme | [Notebook 03](03%20-%20Structures%20de%20Controles.ipynb), [07](07%20-%20Built-in%20Functions.ipynb) |
| 3 | Séquences, dictionnaires et compréhensions | Transformer une collection de données | [Notebook 04](04%20-%20Structures%20de%20données%20(Listes%20et%20Tuples).ipynb), [05](05%20-%20Dictionnaires.ipynb), [06](06%20-%20List%20Comprehension.ipynb) |
| 4 | Modules, programmation orientée objet et réutilisation | Modéliser un objet et structurer un programme | [Notebook 08](08%20-%20Modules%20de%20Bases.ipynb), [09](09%20-%20Programmation%20Orientée%20Objet.ipynb) |
| 5 | Tableaux NumPy, indexation et masques | Explorer et filtrer un tableau | [Notebook 10](10%20-%20Numpy%20(les%20Bases).ipynb), [11](11%20-%20Numpy%20%20Indexing%20Slicing%20Boolean%20Indexing.ipynb) |
| 6 | Statistiques, algèbre linéaire et broadcasting | Calculer et interpréter des résumés numériques | [Notebook 12](12%20-%20Numpy%20Maths%20et%20Statistiques.ipynb), [13](13%20-%20Numpy%20Broadcasting.ipynb), [16](16%20-%20Scipy.ipynb) |
| 7 | Visualisation avec Matplotlib | Construire, annoter et critiquer un graphique | [Notebook 14](14%20-%20Matplotlib%20(les%20Bases).ipynb), [15](15%20-%20Matplotlib%20Top%20Graphiques.ipynb) |
| 8 | DataFrames, nettoyage et analyse exploratoire | Diagnostiquer les valeurs manquantes et les distributions | [Notebook 17](17%20-%20Pandas%20(les%20Bases).ipynb), [27](27%20-%20Exploratory%20Data%20Analysis.ipynb) |
| 9 | Séries temporelles et visualisation statistique | Comparer des tendances et distributions | [Notebook 18](18%20-%20Pandas%20et%20Séries%20Temporelles.ipynb), [19](19%20-%20Seaborn.ipynb) |
| 10 | Apprentissage supervisé : régression et classification | Établir une référence et entraîner un premier modèle | [Notebook 20](20%20-%20Sklearn%20(les%20Bases).ipynb) |
| 11 | Prétraitement, validation et sélection de variables | Construire une évaluation sans fuite de données | [Notebook 21](21%20-%20Sklearn%20%3A%20Model%20Selection.ipynb), [22](22%20-%20Sklearn%20Pre-processing.ipynb), [23](23%20-%20Sklearn%20Feature%20Selection.ipynb) |
| 12 | Apprentissage non supervisé, ensembles et synthèse | Comparer des approches et présenter une analyse reproductible | [Notebook 24](24%20-%20Sklearn%20%3A%20Apprentissage%20Non-supervisé.ipynb), [25](25%20-%20Sklearn%20Ensemble%20Learning.ipynb), [29](29%20-%20Modelisation.ipynb) |

Les notebooks de préparation corrigée et les extensions sont disponibles ici :
[prétraitement corrigé](28%20-%20Prétraitement%20de%20données%20(Corrigé).ipynb),
[pipelines composites](Bonus%20%3A%20Pipelines%20Composites.ipynb) et
[imputation scikit-learn](Bonus%20%3A%20Sklearn%20Imputers.ipynb).

## Organisation d'une séance

Chaque séance est prévue sur **3 heures** : 1 h 30 de CM, 15 minutes de pause et
1 h 15 de TD. Le CM expose les concepts et leurs limites; le TD les met en
pratique dans les notebooks issus de la série vidéo. La présentation de TD
fournit les consignes, les étapes de raisonnement et des espaces de prise de
notes. Les diagrammes sont fournis en source draw.io pour pouvoir être modifiés.

| Ressource | Contenu |
|---|---|
| [Plan de cours](COURSE-PLAN.md) | Objectifs, acquis d'apprentissage, prérequis, progression et évaluation à valider |
| [Cours magistral LaTeX](lecture/slides/course-lectures.tex) | Diapositives Beamer des 12 séances |
| [Diagramme draw.io](lecture/diagrams/python-data-workflow.drawio) | Chaîne de traitement des données, source modifiable |
| [Présentation TD PowerPoint](td/slides/TD-Python-Machine-Learning.pptx) | Diapositives 16:9, notes du présentateur et transitions |
| [Générateur de la présentation](td/slides/build_td_deck.py) | Source reproductible du fichier PowerPoint |
| [Guide de démarrage](HOW-TO.md) | Colab, présentation, compilation LaTeX et attribution des icônes |

Les champs institutionnels (diplôme, semestre, ECTS, enseignant et modalités de
notation) doivent être renseignés et validés par l'équipe pédagogique avant
diffusion officielle.
