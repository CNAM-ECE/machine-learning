# Apprentissage automatique et Deep Learning (CNAM-ECE)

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

## Cours en ligne

1. [Machine Learning Specialization — A. Ng](https://www.coursera.org/specializations/machine-learning-introduction)
2. [Deep Learning Specialization — DeepLearning.AI](https://www.coursera.org/specializations/deep-learning)
3. [FIDLE — CNRS / MIAI](https://fidle.cnrs.fr)
4. [Practical Deep Learning for Coders — fast.ai](https://course.fast.ai)
5. [CS229 Machine Learning — Stanford](https://cs229.stanford.edu)
6. [CS231n Deep Learning for Computer Vision — Stanford](https://cs231n.stanford.edu)
7. [MIT 6.S191 Introduction to Deep Learning](http://introtodeeplearning.com)
8. [Kaggle Learn](https://www.kaggle.com/learn)

## Livres

1. [An Introduction to Statistical Learning (Python) — G. James et al.](https://www.statlearning.com)
2. [Deep Learning — I. Goodfellow, Y. Bengio, A. Courville](https://www.deeplearningbook.org)
3. [Dive into Deep Learning — A. Zhang et al.](https://d2l.ai)
4. [Neural Networks and Deep Learning — M. Nielsen](http://neuralnetworksanddeeplearning.com)
5. [Probabilistic Machine Learning — K. Murphy](https://probml.github.io/pml-book/)
6. [Pattern Recognition and Machine Learning — C. Bishop](https://www.microsoft.com/en-us/research/people/cmbishop/prml-book/)

## Blogs et explications visuelles

1. [3Blue1Brown : Neural Networks](https://www.3blue1brown.com/topics/neural-networks)
2. [StatQuest](https://statquest.org)
3. [Distill](https://distill.pub)
4. [Christopher Olah](https://colah.github.io)
5. [Andrej Karpathy](https://karpathy.github.io)
6. [Lilian Weng](https://lilianweng.github.io)
7. [Jay Alammar](https://jalammar.github.io)
8. [Sebastian Raschka](https://sebastianraschka.com/blog/)

## Documentation de référence

1. [scikit-learn](https://scikit-learn.org/stable/user_guide.html)
2. [NumPy](https://numpy.org/doc/stable/)
3. [Pandas](https://pandas.pydata.org/docs/user_guide/)
4. [Keras](https://keras.io/guides/)
5. [PyTorch](https://pytorch.org/tutorials/)

## Sources et attribution

1. [Python spécial Machine Learning — MachineLearnia](https://www.youtube.com/playlist?list=PLO_fdPEVlfKqMDNmCFzQISI2H_nJcEDJq)
2. [Deep Learning — MachineLearnia](https://github.com/MachineLearnia/Deep-Learning-Youtube)
