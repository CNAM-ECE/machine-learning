# Fondamentaux de l'intelligence artificielle

Supports de cours universitaires en deux parcours successifs. Chaque parcours contient trois dossiers :

- **`lecture/`** : fiche pédagogique, diapositives Beamer (thème commun `beamerthemeCNAM.sty`) et schémas draw.io éditables;
- **`td/`** : un dossier par séance (notebook de TD et données);
- **`notes/`** : notes théoriques détaillées.

```text
├── machine-learning/   # 12 séances : Python, NumPy, Pandas, visualisation, scikit-learn
│   ├── lecture/  td/  notes/
├── deep-learning/      # 6 séances : neurone, rétropropagation, réseaux profonds, Keras
│   ├── lecture/  td/  notes/
└── seminaires/         # notes de séminaires de recherche (e.g., AI-powered AI)
```

| N° | Parcours | Thèmes principaux | Accès |
|:--:|:--|:--|:--:|
| 1 | **Fondamentaux de l'apprentissage automatique** | Python, NumPy, Pandas, Matplotlib, apprentissage supervisé et non supervisé, validation | [ML course](machine-learning/README.md) |
| 2 | **Deep Learning** | Neurone artificiel, descente de gradient, rétropropagation, réseaux profonds, Keras | [DL course](deep-learning/README.md) |

Le second parcours suppose acquis NumPy et la démarche d'évaluation du premier.

Le dossier [`seminaires/`](seminaires/README.md) rassemble les notes de séminaires de recherche, complémentaires aux deux parcours.

## Démarrage rapide

- Ouvrir un notebook `TDnn-code.ipynb` et cliquer sur le badge *Open in Colab*, ou l'exécuter localement avec Jupyter.
- Compiler les diapositives d'un parcours :

  ```bash
  latexmk -pdf -cd machine-learning/lecture/slides/course-lectures.tex
  latexmk -pdf -cd deep-learning/lecture/slides/course-lectures.tex
  ```

- Ouvrir les schémas `.drawio` dans [diagrams.net](https://app.diagrams.net).

## Environnement Python

Python 3.12 est recommandé (compatible avec TensorFlow). Depuis la racine du dépôt :

```bash
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m ipykernel install --user --name cnam-ml --display-name "Python (CNAM ML)"
.venv\Scripts\jupyter lab
```

Sous macOS ou Linux, remplacer `py -3.12` par `python3.12` et `.venv\Scripts\` par `.venv/bin/`. Dans Jupyter ou VS Code, choisir le noyau **Python (CNAM ML)**.

## Documentation de référence

1. [scikit-learn](https://scikit-learn.org/stable/user_guide.html)
2. [NumPy](https://numpy.org/doc/stable/)
3. [Pandas](https://pandas.pydata.org/docs/user_guide/)
4. [Keras](https://keras.io/guides/)
5. [PyTorch](https://pytorch.org/tutorials/)

## Sources et attribution

1. [Python spécial Machine Learning — MachineLearnia](https://www.youtube.com/playlist?list=PLO_fdPEVlfKqMDNmCFzQISI2H_nJcEDJq)
2. [Deep Learning — MachineLearnia](https://github.com/MachineLearnia/Deep-Learning-Youtube)
