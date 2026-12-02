# Fiche pédagogique : Deep Learning

## Identification du cours

| Champ | Valeur |
|---|---|
| Intitulé | Deep Learning : du neurone artificiel aux réseaux profonds |
| Niveau / diplôme | À définir par l'établissement |
| Semestre / année universitaire | À renseigner |
| Responsable pédagogique | À renseigner |
| Volume horaire proposé | 6 séances × 3 h = 18 h de présence |
| Répartition par séance | 1 h 30 CM + 15 min de pause + 1 h 15 TD |
| ECTS | À valider selon la maquette de formation |
| Prérequis | Cours *Fondamentaux de l'apprentissage automatique* (NumPy, scikit-learn); dérivées et produit matriciel |

## Acquis d'apprentissage visés

À l'issue du cours, l'étudiant sera capable de :

1. formuler un neurone artificiel comme un modèle probabiliste et dériver la log loss par maximum de vraisemblance;
2. calculer des gradients avec la règle de dérivation en chaîne et implémenter la descente de gradient vectorisée;
3. écrire la propagation avant et la rétropropagation d'un réseau à $C$ couches en contrôlant les dimensions;
4. diagnostiquer normalisation, convergence et sur-apprentissage à partir de courbes d'apprentissage;
5. construire, entraîner et évaluer un réseau multicouche avec Keras.

## Progression

| Séance | Concepts du CM | Production attendue en TD | Notebook source |
|---|---|---|---|
| 1 | Neurone, sigmoïde, log loss | Fonctions `model` et `log_loss` testées | 01_Premier_neurone |
| 2 | Gradients, descente, vectorisation | Neurone entraîné, frontière de décision, vérification du gradient | 01_Premier_neurone |
| 3 | Normalisation, généralisation | Courbes apprentissage/test commentées | 02_Application_catdog |
| 4 | Réseau à deux couches, rétropropagation | Réseau qui sépare des cercles concentriques | 03_ANN_2couches |
| 5 | Réseaux profonds, gradient évanescent | Code générique à $C$ couches, comparaison d'architectures | 04_ANN_profond |
| 6 | ReLU, softmax, entropie croisée, Adam | Modèle MNIST évalué, matrice de confusion | Tensorflow_MNIST |

## Évaluation

Les modalités et pondérations doivent être fixées conformément aux règles de
l'établissement. Critères recommandés : exactitude des dérivations, correction
du code, contrôle des dimensions, interprétation des courbes et justification
des choix d'hyperparamètres.

## Références

- MachineLearnia, série vidéo *Deep Learning* et [notebooks](https://github.com/MachineLearnia/Deep-Learning-Youtube).
- I. Goodfellow, Y. Bengio, A. Courville, *Deep Learning*, MIT Press, 2016. <https://www.deeplearningbook.org>
- M. Nielsen, *Neural Networks and Deep Learning*, 2015. <http://neuralnetworksanddeeplearning.com>
- A. Zhang, Z. Lipton, M. Li, A. Smola, *Dive into Deep Learning*. <https://d2l.ai>
