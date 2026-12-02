# Approfondir les fondamentaux de l'apprentissage automatique

Supports de cours universitaires en deux parcours successifs. Chaque parcours contient trois dossiers :

- **`lecture/`** : fiche pédagogique, diapositives Beamer (thème commun
  `beamerthemeCNAM.sty`) et schémas draw.io éditables;
- **`td/`** : un dossier par séance (notebook de TD, notebooks sources et
  données);
- **`notes/`** : notes théoriques détaillées.

```text
├── machine-learning/   # 12 séances : Python, NumPy, Pandas, visualisation, scikit-learn
│   ├── lecture/  td/  notes/
└── deep-learning/      # 6 séances : neurone, rétropropagation, réseaux profonds, Keras
    ├── lecture/  td/  notes/
```

| N° | Parcours | Thèmes principaux | Accès |
|:--:|:--|:--|:--:|
| 1 | **Fondamentaux de l'apprentissage automatique** | Python · NumPy · Pandas · Matplotlib · apprentissage supervisé et non supervisé · validation | [Ouvrir →](machine-learning/README.md) |
| 2 | **Deep Learning** | Neurone artificiel · descente de gradient · rétropropagation · réseaux profonds · Keras | [Ouvrir →](deep-learning/README.md) |

Le second parcours suppose acquis NumPy et la démarche d'évaluation du premier.

## Démarrage rapide

- Ouvrir un notebook `TDnn-code.ipynb` et cliquer sur le badge
  *Open in Colab*, ou l'exécuter localement avec Jupyter.
- Compiler les diapositives d'un parcours :

  ```bash
  latexmk -pdf -cd machine-learning/lecture/slides/course-lectures.tex
  latexmk -pdf -cd deep-learning/lecture/slides/course-lectures.tex
  ```

- Ouvrir les schémas `.drawio` dans [diagrams.net](https://app.diagrams.net).

## Documentation de référence

1. [scikit-learn](https://scikit-learn.org/stable/user_guide.html)
2. [NumPy](https://numpy.org/doc/stable/)
3. [Pandas](https://pandas.pydata.org/docs/user_guide/)
4. [Keras](https://keras.io/guides/)
5. [PyTorch](https://pytorch.org/tutorials/)

## Sources et attribution

1. [Python spécial Machine Learning — MachineLearnia](https://www.youtube.com/playlist?list=PLO_fdPEVlfKqMDNmCFzQISI2H_nJcEDJq)
2. [Deep Learning — MachineLearnia](https://github.com/MachineLearnia/Deep-Learning-Youtube)
