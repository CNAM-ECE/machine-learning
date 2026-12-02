# Deep Learning : du neurone artificiel aux réseaux profonds

Support de cours universitaire (cours magistral, travaux dirigés et notes). Le cours construit un réseau de neurones à partir de ses équations, l'implémente en NumPy, puis passe à Keras.

## Structure

```text
deep-learning/
├── lecture/
│   ├── COURSE-PLAN.md                         # Fiche pédagogique
│   ├── diagrams/deep-learning-architectures.drawio  # 5 schémas éditables (équations LaTeX)
│   └── slides/                                # Diapositives Beamer et thème CNAM
├── td/
│   ├── build_td_notebooks.py                  # Met à jour les notes des notebooks de TD
│   └── tdNN-*/                                # Notebook de TD et données
└── notes/                                     # Notes théoriques détaillées
```

## Séances

Chaque séance dure **3 heures** : 1 h 30 de CM, 15 min de pause, 1 h 15 de TD.

| Séance | Cours magistral | TD | Notebook |
|---|---|---|---|
| 1 | Neurone artificiel, sigmoïde, log loss | Implémenter un neurone | [TD01](td/td01-premier-neurone/TD01-code.ipynb) |
| 2 | Gradients, descente de gradient, vectorisation | Entraîner et tracer la frontière | [TD01](td/td01-premier-neurone/TD01-code.ipynb) |
| 3 | Normalisation, généralisation, sur-apprentissage | Chat ou chien sur images 64×64 | [TD02](td/td02-chat-chien/TD02-code.ipynb) |
| 4 | Réseau à deux couches, rétropropagation | Classer des cercles concentriques | [TD03](td/td03-reseau-deux-couches/TD03-code.ipynb) |
| 5 | Réseau profond à $C$ couches | Généraliser le code à $C$ couches | [TD04](td/td04-reseau-profond/TD04-code.ipynb) |
| 6 | Keras : ReLU, softmax, entropie croisée, Adam | Classer MNIST | [TD05](td/td05-keras-mnist/TD05-code.ipynb) |

Chaque notebook `TDnn-code.ipynb` contient un rappel théorique, le code de la vidéo, des **notes** placées juste avant chaque fonction (équation correspondante) et trois exercices. Les sorties enregistrées sont retirées.

## Utilisation

- **Colab :** ouvrir un notebook et cliquer sur le badge *Open in Colab*. Pour le TD02, téléverser `utilities.py` et le dossier `dataset/` à côté du notebook. Le TD05 installe TensorFlow si nécessaire.
- **En local :** voir la section *Environnement Python* du [README principal](../README.md).
- **Mettre à jour les notes** après modification de `SESSIONS` dans le script : `python deep-learning/td/build_td_notebooks.py` (le code des notebooks est conservé).
- **Compiler les diapositives :** `latexmk -pdf -cd deep-learning/lecture/slides/course-lectures.tex`.
- **Schémas :** ouvrir le fichier `.drawio` dans [diagrams.net](https://app.diagrams.net) (le rendu des équations est activé : *Extras → Typesetting*).

## Source

Notebooks et données adaptés de la série vidéo *Deep Learning* de MachineLearnia : [MachineLearnia/Deep-Learning-Youtube](https://github.com/MachineLearnia/Deep-Learning-Youtube). Les diapositives, schémas, notes et exercices ajoutent une progression pédagogique et ne remplacent pas les ressources originales.
