# Apprentissage automatique et Deep Learning (CNAM-ECE)

Supports de cours universitaires en deux parcours successifs. Le premier mène
de la programmation Python à une démarche complète d'analyse et de
modélisation avec scikit-learn. Le second construit les réseaux de neurones à
partir de leurs équations, les implémente en NumPy, puis passe à Keras.

Chaque parcours contient trois dossiers :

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

| Parcours | Volume | Contenu | Point d'entrée |
|---|---|---|---|
| Python et apprentissage automatique | 12 × 3 h | Python, NumPy, Pandas, Matplotlib, apprentissage supervisé et non supervisé, validation | [machine-learning/README.md](machine-learning/README.md) |
| Deep Learning | 6 × 3 h | Neurone artificiel, descente de gradient, rétropropagation, réseaux profonds, Keras | [deep-learning/README.md](deep-learning/README.md) |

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

## Pour aller plus loin

### Cours en ligne

| Ressource | Niveau | Intérêt |
|---|---|---|
| [Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction), A. Ng | Débutant | Bases mathématiques et intuition des modèles classiques |
| [Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning), DeepLearning.AI | Intermédiaire | Même notation que le cours de Deep Learning ($W^{[c]}$, $dZ^{[c]}$) |
| [FIDLE](https://fidle.cnrs.fr), CNRS / MIAI | Intermédiaire | Formation en français, du réseau dense aux transformers |
| [Practical Deep Learning for Coders](https://course.fast.ai), fast.ai | Intermédiaire | Approche par projets, PyTorch |
| [CS229](https://cs229.stanford.edu) et [CS231n](https://cs231n.stanford.edu), Stanford | Avancé | Fondements théoriques; réseaux convolutifs pour la vision |
| [MIT 6.S191](http://introtodeeplearning.com) | Intermédiaire | Panorama court et à jour, avec TP |
| [Kaggle Learn](https://www.kaggle.com/learn) | Débutant | Micro-cours pratiques et jeux de données réels |

### Livres (versions en ligne)

- G. James et al., *An Introduction to Statistical Learning (Python)* : <https://www.statlearning.com>
- I. Goodfellow, Y. Bengio, A. Courville, *Deep Learning* : <https://www.deeplearningbook.org>
- A. Zhang et al., *Dive into Deep Learning* (code exécutable) : <https://d2l.ai>
- M. Nielsen, *Neural Networks and Deep Learning* : <http://neuralnetworksanddeeplearning.com>
- K. Murphy, *Probabilistic Machine Learning* : <https://probml.github.io/pml-book/>
- C. Bishop, *Pattern Recognition and Machine Learning* : <https://www.microsoft.com/en-us/research/people/cmbishop/prml-book/>

### Blogs et explications visuelles

- [3Blue1Brown : Neural Networks](https://www.3blue1brown.com/topics/neural-networks) — intuition géométrique de la rétropropagation.
- [StatQuest](https://statquest.org) — statistiques et modèles expliqués pas à pas.
- [Distill](https://distill.pub) — articles interactifs de référence.
- [Christopher Olah](https://colah.github.io) — réseaux récurrents, rétropropagation, visualisation.
- [Andrej Karpathy](https://karpathy.github.io) — implémentations minimales et retours d'expérience.
- [Lilian Weng](https://lilianweng.github.io) — synthèses détaillées de la littérature récente.
- [Jay Alammar](https://jalammar.github.io) — explications illustrées (attention, transformers).
- [Sebastian Raschka](https://sebastianraschka.com/blog/) — apprentissage automatique et grands modèles de langage.

### Documentation de référence

[scikit-learn](https://scikit-learn.org/stable/user_guide.html) ·
[NumPy](https://numpy.org/doc/stable/) ·
[Pandas](https://pandas.pydata.org/docs/user_guide/) ·
[Keras](https://keras.io/guides/) ·
[PyTorch](https://pytorch.org/tutorials/)

## Sources et attribution

Les notebooks de TD s'appuient sur les séries vidéo de MachineLearnia :
[Python spécial Machine Learning](https://www.youtube.com/playlist?list=PLO_fdPEVlfKqMDNmCFzQISI2H_nJcEDJq)
et [Deep Learning](https://github.com/MachineLearnia/Deep-Learning-Youtube).
Les diapositives, schémas, notes et exercices ajoutent une progression
pédagogique et ne remplacent pas les ressources originales.
