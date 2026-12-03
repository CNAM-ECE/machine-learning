#!/usr/bin/env python3
"""Refresh the theory notes of the deep-learning TD notebooks in place.

Each ``TDnn-code.ipynb`` holds the MachineLearnia video code (cells whose id
is ``dl-tdNN-cell-*``). This script keeps those cells, clears their outputs and
rebuilds everything around them from ``SESSIONS``: Colab badge, objectives,
theory summary, notes (equations) placed just before the code they explain,
and closing exercises. Edit ``SESSIONS``, then run:

    python deep-learning/td/build_td_notebooks.py
"""

import copy
import json
from pathlib import Path

COURSE = Path(__file__).resolve().parents[1]
ROOT = COURSE.parent
REPO_URL = "https://colab.research.google.com/github/CNAM-ECE/machine-learning/blob/master"

# --------------------------------------------------------------------------
# Session content. ``notes`` maps a text marker found in a source cell to the
# markdown note inserted before the first cell containing that marker.
# --------------------------------------------------------------------------
SESSIONS = [
    {
        "folder": "td01-premier-neurone",
        "source": "01_Premier_neurone.ipynb",
        "title": "Premier neurone artificiel",
        "goal": "Implémenter un neurone (régression logistique) et l'entraîner par descente de gradient.",
        "stop_at": "# Exercice - Cat vs Dog",
        "summary": r"""## Rappels théoriques

Données : $X \in \mathbb{R}^{m \times n}$ ($m$ exemples, $n$ variables), $y \in \{0,1\}^{m \times 1}$.

| Étape | Équation |
|---|---|
| Modèle linéaire | $Z = XW + b$, avec $W \in \mathbb{R}^{n \times 1}$, $b \in \mathbb{R}$ |
| Activation | $A = \sigma(Z) = \dfrac{1}{1 + e^{-Z}}$ |
| Coût (log loss) | $\mathcal{L} = -\dfrac{1}{m} \sum_{i=1}^{m} \big[ y_i \log a_i + (1 - y_i) \log(1 - a_i) \big]$ |
| Gradients | $\dfrac{\partial \mathcal{L}}{\partial W} = \dfrac{1}{m} X^\top (A - y)$, $\quad \dfrac{\partial \mathcal{L}}{\partial b} = \dfrac{1}{m} \sum_i (a_i - y_i)$ |
| Mise à jour | $W \leftarrow W - \alpha \, \dfrac{\partial \mathcal{L}}{\partial W}$, $\quad b \leftarrow b - \alpha \, \dfrac{\partial \mathcal{L}}{\partial b}$ |
""",
        "notes": {
            "def initialisation": r"""### Initialisation
$W \sim \mathcal{N}(0, 1)^{n \times 1}$ et $b \sim \mathcal{N}(0, 1)$. Pour un seul neurone, le coût est convexe : le point de départ n'influence que la durée de la convergence.""",
            "def model": r"""### Modèle
Chaque exemple reçoit un score $z_i = w^\top x_i + b$, transformé en probabilité $a_i = \sigma(z_i) = P(y_i = 1 \mid x_i)$. La sigmoïde vérifie $\sigma'(z) = \sigma(z)\,(1 - \sigma(z))$.""",
            "def log_loss": r"""### Fonction coût
On modélise $y_i$ par une loi de Bernoulli : $P(y_i \mid x_i) = a_i^{\,y_i} (1 - a_i)^{1 - y_i}$. Maximiser la vraisemblance $\prod_i P(y_i \mid x_i)$ revient à minimiser la log loss
$$\mathcal{L} = -\frac{1}{m} \sum_{i=1}^{m} \big[ y_i \log a_i + (1 - y_i) \log (1 - a_i) \big].$$""",
            "def gradients": r"""### Gradients (règle de dérivation en chaîne)
$$\frac{\partial \mathcal{L}}{\partial w_j} = \frac{1}{m} \sum_i \underbrace{\frac{\partial \mathcal{L}_i}{\partial a_i}}_{\frac{a_i - y_i}{a_i(1 - a_i)}} \; \underbrace{\frac{\partial a_i}{\partial z_i}}_{a_i(1 - a_i)} \; \underbrace{\frac{\partial z_i}{\partial w_j}}_{x_{ij}} = \frac{1}{m} \sum_i (a_i - y_i)\, x_{ij}$$
Forme vectorisée : $\nabla_W \mathcal{L} = \frac{1}{m} X^\top (A - y)$, de même forme $(n, 1)$ que $W$.""",
            "def update": r"""### Descente de gradient
$\theta \leftarrow \theta - \alpha \nabla_\theta \mathcal{L}$. Le pas $\alpha$ (*learning rate*) fixe le compromis : trop petit, la convergence est lente ; trop grand, le coût oscille ou diverge.""",
            "def predict": r"""### Prédiction
$\hat{y} = \mathbb{1}[a \geq 0{,}5] = \mathbb{1}[z \geq 0]$ : la frontière de décision $w^\top x + b = 0$ est un hyperplan.""",
            "# 3. Frontiere": r"""### Frontière de décision en dimension 2
$w_1 x_1 + w_2 x_2 + b = 0 \iff x_2 = -\dfrac{w_1 x_1 + b}{w_2}$.""",
        },
        "exercises": [
            "Tracer la courbe de coût pour $\\alpha \\in \\{0{,}01;\\ 0{,}1;\\ 1\\}$ et commenter la vitesse de convergence.",
            "Vérifier numériquement le gradient : comparer $\\partial \\mathcal{L} / \\partial w_1$ à $\\big(\\mathcal{L}(w_1 + \\varepsilon) - \\mathcal{L}(w_1 - \\varepsilon)\\big) / 2\\varepsilon$.",
            "Pourquoi un seul neurone ne peut-il pas séparer des données en cercles concentriques ?",
        ],
    },
    {
        "folder": "td02-chat-chien",
        "source": "02_Application_catdog.ipynb",
        "title": "Application : chat ou chien",
        "goal": "Appliquer le neurone à des images, diagnostiquer le sur-apprentissage et étudier l'effet de la normalisation.",
        "summary": r"""## Rappels théoriques

- **Vectorisation d'une image :** une image $64 \times 64$ devient un vecteur $x \in \mathbb{R}^{4096}$ (`reshape`).
- **Normalisation :** $x' = x / 255 \in [0, 1]$, ou standardisation $x' = (x - \mu) / s$. Des variables de même échelle donnent des courbes de niveau du coût plus circulaires, donc une descente de gradient plus stable.
- **Stabilité numérique :** $\log(a + \varepsilon)$ avec $\varepsilon = 10^{-15}$ évite $\log 0$ lorsque $a$ sature à 0 ou 1.
- **Généralisation :** comparer $\mathcal{L}_{\text{train}}$ et $\mathcal{L}_{\text{test}}$ au cours des itérations. Un écart croissant signale un **sur-apprentissage** ($4\,096 + 1$ paramètres pour le neurone).
""",
        "notes": {
            "def log_loss": r"""### Log loss stabilisée
$\mathcal{L} = -\frac{1}{m} \sum_i \big[ y_i \log(a_i + \varepsilon) + (1 - y_i) \log(1 - a_i + \varepsilon) \big]$.""",
            "def artificial_neuron": r"""### Courbes d'apprentissage
On enregistre, toutes les 10 itérations, le coût et l'exactitude sur l'apprentissage **et** sur le test : $\text{acc} = \frac{1}{m} \sum_i \mathbb{1}[\hat{y}_i = y_i]$.""",
            "X_train_reshape =": r"""### Des images à la matrice $X$
Chaque image est une matrice de $64 \times 64$ pixels (niveaux de gris de 0 à 255). `reshape` la déplie ligne par ligne en un vecteur de $4\,096$ valeurs :

$$\begin{bmatrix} p_{1,1} & p_{1,2} & \cdots & p_{1,64} \\ p_{2,1} & p_{2,2} & \cdots & p_{2,64} \\ \vdots & \vdots & \ddots & \vdots \\ p_{64,1} & p_{64,2} & \cdots & p_{64,64} \end{bmatrix} \;\longrightarrow\; \begin{bmatrix} p_{1,1} & \cdots & p_{1,64} & p_{2,1} & \cdots & p_{64,64} \end{bmatrix}$$

Les $m$ images empilées forment la matrice $X$, une ligne par image et une colonne par pixel. Toutes les prédictions sont alors calculées par un seul produit matriciel :

$$\underbrace{\begin{bmatrix} x^{(1)}_1 & x^{(1)}_2 & \cdots & x^{(1)}_{4096} \\ x^{(2)}_1 & x^{(2)}_2 & \cdots & x^{(2)}_{4096} \\ \vdots & \vdots & \ddots & \vdots \\ x^{(m)}_1 & x^{(m)}_2 & \cdots & x^{(m)}_{4096} \end{bmatrix}}_{X \,:\, (m,\ 4096)} \underbrace{\begin{bmatrix} w_1 \\ w_2 \\ \vdots \\ w_{4096} \end{bmatrix}}_{W \,:\, (4096,\ 1)} + \; b \;=\; \underbrace{\begin{bmatrix} z^{(1)} \\ z^{(2)} \\ \vdots \\ z^{(m)} \end{bmatrix}}_{Z \,:\, (m,\ 1)}$$

Contrôle : `X_train_reshape.shape` vaut $(m, 4096)$ et `W.shape` vaut $(4096, 1)$.""",
            "X[:, 1] = X[:, 1]": r"""> **Note : Raison de normaliser**
> Sans normalisation, $z = \sum_{j=1}^{4096} w_j x_j + b$ additionne $4\,096$ termes avec $x_j \in [0, 255]$ et $w_j \sim \mathcal{N}(0, 1)$ : $|z|$ atteint plusieurs milliers.
>
> - **Saturation :** $\sigma(z)$ vaut exactement 0 ou 1 en virgule flottante, donc $\log(a)$ ou $\log(1 - a)$ diverge et le coût devient `inf` ou `nan` (d'où le $\varepsilon$ de la log loss).
> - **Gradient nul :** $\sigma'(z) = a (1 - a) \approx 0$, les paramètres ne bougent presque plus.
> - **Échelles :** $\dfrac{\partial \mathcal{L}}{\partial w_j} = \dfrac{1}{m} \sum_i (a_i - y_i)\, x^{(i)}_j$ est proportionnel à $x_j$ : une variable 255 fois plus grande impose un pas 255 fois plus petit pour rester stable.
>
> Normalisation min-max : $x' = \dfrac{x - x_{\min}}{x_{\max} - x_{\min}} = \dfrac{x}{255} \in [0, 1]$, calculée sur l'apprentissage puis appliquée telle quelle au test.""",
            "history, b, Loss, Params1, Params2 = artificial_neuron_2": r"""> **Note : Expérience sur la normalisation.**
> Le coût est tracé dans l'espace des paramètres $(w_1, w_2)$. Multiplier la variable $x_2$ par un facteur $k$ multiplie le gradient selon $w_2$ par $k$ : les courbes de niveau s'étirent en ellipses, le gradient n'est plus orienté vers le minimum et la descente zigzague. Avec des variables de même échelle, les courbes sont presque circulaires et la descente va droit au minimum.""",
        },
        "exercises": [
            "Relever le score final sur l'apprentissage et sur le test. Le modèle généralise-t-il ?",
            "Dans l'expérience de normalisation, remplacer `X[:, 1] * 1` par `X[:, 1] * 10`, puis comparer les trajectoires.",
            "Proposer deux moyens de réduire le sur-apprentissage observé.",
        ],
    },
    {
        "folder": "td03-reseau-deux-couches",
        "source": "03_ANN_2couches.ipynb",
        "title": "Réseau de neurones à deux couches",
        "goal": "Écrire la propagation avant et la rétropropagation d'un réseau à une couche cachée.",
        "summary": r"""## Rappels théoriques

Convention : les exemples sont en **colonnes**, $X \in \mathbb{R}^{n_0 \times m}$, $y \in \{0,1\}^{n_2 \times m}$.

| | Couche 1 (cachée) | Couche 2 (sortie) |
|---|---|---|
| Paramètres | $W^{[1]} \in \mathbb{R}^{n_1 \times n_0}$, $b^{[1]} \in \mathbb{R}^{n_1 \times 1}$ | $W^{[2]} \in \mathbb{R}^{n_2 \times n_1}$, $b^{[2]} \in \mathbb{R}^{n_2 \times 1}$ |
| Propagation avant | $Z^{[1]} = W^{[1]} X + b^{[1]}$, $A^{[1]} = \sigma(Z^{[1]})$ | $Z^{[2]} = W^{[2]} A^{[1]} + b^{[2]}$, $A^{[2]} = \sigma(Z^{[2]})$ |
| Rétropropagation | $dZ^{[1]} = W^{[2]\top} dZ^{[2]} \odot A^{[1]} (1 - A^{[1]})$ | $dZ^{[2]} = A^{[2]} - y$ |
| Gradients | $dW^{[1]} = \frac{1}{m} dZ^{[1]} X^\top$, $db^{[1]} = \frac{1}{m} \sum dZ^{[1]}$ | $dW^{[2]} = \frac{1}{m} dZ^{[2]} A^{[1]\top}$, $db^{[2]} = \frac{1}{m} \sum dZ^{[2]}$ |

($\odot$ : produit terme à terme ; $\sum$ : somme sur l'axe des exemples.)
""",
        "notes": {
            "def initialisation": r"""### Initialisation
$W^{[c]}$ aléatoire **brise la symétrie** : si tous les poids étaient égaux, les $n_1$ neurones cachés calculeraient la même fonction et recevraient le même gradient. Les biais peuvent être nuls.""",
            "def forward_propagation": r"""### Propagation avant
$A^{[0]} = X \;\to\; Z^{[1]} = W^{[1]} A^{[0]} + b^{[1]} \;\to\; A^{[1]} = \sigma(Z^{[1]}) \;\to\; Z^{[2]} = W^{[2]} A^{[1]} + b^{[2]} \;\to\; A^{[2]} = \sigma(Z^{[2]})$.
Le biais $b^{[c]}$ de forme $(n_c, 1)$ est diffusé (*broadcasting*) sur les $m$ colonnes.""",
            "def back_propagation": r"""### Rétropropagation
On note $dZ = \partial \mathcal{L} / \partial Z$. Avec la log loss et une sortie sigmoïde, $dZ^{[2]} = A^{[2]} - y$. La règle de dérivation en chaîne propage l'erreur vers la couche précédente :
$$dZ^{[1]} = \underbrace{W^{[2]\top} dZ^{[2]}}_{\partial \mathcal{L} / \partial A^{[1]}} \odot \underbrace{A^{[1]} (1 - A^{[1]})}_{\sigma'(Z^{[1]})}.$$
Contrôle : `dW` a toujours la forme de `W`, et `db` celle de `b`.""",
            "def update": r"""### Mise à jour
Pour chaque couche $c$ : $W^{[c]} \leftarrow W^{[c]} - \alpha\, dW^{[c]}$, $\; b^{[c]} \leftarrow b^{[c]} - \alpha\, db^{[c]}$.""",
            "make_circles(n_samples": r"""### Jeu de données non linéairement séparable
Deux cercles concentriques : aucune droite ne les sépare. La couche cachée construit une représentation $A^{[1]}$ dans laquelle la sortie redevient linéairement séparable.""",
        },
        "exercises": [
            "Écrire à la main les formes de $W^{[1]}, b^{[1]}, W^{[2]}, b^{[2]}, A^{[1]}, A^{[2]}$ pour $n_0 = 2$, $n_1 = 32$, $m = 100$.",
            "Entraîner le réseau avec $n_1 \\in \\{2, 4, 32\\}$ et comparer les frontières de décision.",
            "Que se passe-t-il si l'on initialise $W^{[1]}$ à zéro ? Vérifier expérimentalement.",
        ],
    },
    {
        "folder": "td04-reseau-profond",
        "source": "04_ANN_profond.ipynb",
        "title": "Réseau de neurones profond",
        "goal": "Généraliser propagation et rétropropagation à un réseau de $C$ couches.",
        "summary": r"""## Rappels théoriques

Pour $c = 1, \dots, C$, avec $A^{[0]} = X$ :

$$Z^{[c]} = W^{[c]} A^{[c-1]} + b^{[c]}, \qquad A^{[c]} = \sigma(Z^{[c]}).$$

Rétropropagation, de $c = C$ à $c = 1$, avec $dZ^{[C]} = A^{[C]} - y$ :

$$dW^{[c]} = \frac{1}{m} dZ^{[c]} A^{[c-1]\top}, \qquad db^{[c]} = \frac{1}{m} \sum dZ^{[c]}, \qquad dZ^{[c-1]} = W^{[c]\top} dZ^{[c]} \odot A^{[c-1]} (1 - A^{[c-1]}).$$

Nombre de paramètres : $\sum_{c=1}^{C} n_c (n_{c-1} + 1)$.
""",
        "notes": {
            "def initialisation": r"""### Initialisation générique
`dimensions = [n_0, n_1, ..., n_C]` ; pour chaque couche $c$, $W^{[c]} \in \mathbb{R}^{n_c \times n_{c-1}}$ et $b^{[c]} \in \mathbb{R}^{n_c \times 1}$. Le dictionnaire contient donc $2C$ entrées, d'où `C = len(parametres) // 2`.""",
            "def forward_propagation": r"""### Propagation avant (boucle sur les couches)
Toutes les activations $A^{[0]}, \dots, A^{[C]}$ sont conservées : la rétropropagation en a besoin.""",
            "def back_propagation": r"""### Rétropropagation (boucle inversée)
Comme $\sigma'(z) \leq 1/4$, le gradient est multiplié par un facteur au plus $\tfrac{1}{4}\lVert W \rVert$ à chaque couche. Avec des sigmoïdes, il peut donc **s'évanouir** dans les premières couches, ce qui motive ReLU et des initialisations adaptées (TD05).""",
            "def deep_neural_network": r"""### Boucle d'apprentissage
Une itération : propagation avant, calcul du coût, rétropropagation, puis mise à jour. Les hyperparamètres sont `hidden_layers`, `learning_rate` et `n_iter`.""",
        },
        "exercises": [
            "Calculer le nombre de paramètres du réseau `(2, 16, 16, 16, 1)`.",
            "Comparer `hidden_layers=(16,)`, `(16, 16, 16)` et `(32, 32, 32, 32)` : coût final et temps de calcul.",
            "Afficher la norme de $dW^{[1]}$ et de $dW^{[C]}$ au cours des itérations. Observe-t-on un gradient évanescent ?",
        ],
    },
    {
        "folder": "td05-keras-mnist",
        "source": "05_Tensorflow_MNIST_debutants.ipynb",
        "title": "Keras et MNIST",
        "goal": "Construire, entraîner et évaluer un réseau multicouche pour une classification à 10 classes avec Keras.",
        "summary": r"""## Rappels théoriques

| Élément | Définition |
|---|---|
| ReLU | $\mathrm{ReLU}(z) = \max(0, z)$, dérivée 1 si $z > 0$ (limite l'évanouissement du gradient) |
| Softmax | $\hat{p}_k = \dfrac{e^{z_k}}{\sum_{j=1}^{K} e^{z_j}}$, avec $\sum_k \hat{p}_k = 1$ |
| Entropie croisée | $\mathcal{L} = -\dfrac{1}{m} \sum_{i=1}^{m} \log \hat{p}_{i, y_i}$ (étiquettes entières : *sparse*) |
| Adam | $m_t = \beta_1 m_{t-1} + (1 - \beta_1) g_t$, $\; v_t = \beta_2 v_{t-1} + (1 - \beta_2) g_t^2$, $\; \theta \leftarrow \theta - \alpha \dfrac{\hat{m}_t}{\sqrt{\hat{v}_t} + \epsilon}$ |
| Époque | un passage complet sur les données d'apprentissage, par mini-lots (32 exemples par défaut) |
""",
        "notes": {
            "keras.layers.Flatten": r"""### Architecture
$28 \times 28 \to 784 \to 128\ (\mathrm{ReLU}) \to 128\ (\mathrm{ReLU}) \to 10$ (logits).
Paramètres : $784 \cdot 128 + 128 = 100\,480$ ; $128 \cdot 128 + 128 = 16\,512$ ; $128 \cdot 10 + 10 = 1\,290$, soit **118 282** au total (à vérifier avec `model.summary()`).""",
            "model.compile": r"""### Compilation
`from_logits=True` : la softmax est intégrée au calcul du coût, ce qui est numériquement plus stable que d'appliquer la softmax puis le logarithme.""",
            "prediction_model": r"""### Prédiction
On ajoute une couche `Softmax` pour obtenir des probabilités, puis $\hat{y} = \arg\max_k \hat{p}_k$.""",
        },
        "exercises": [
            "Afficher `model.summary()` et vérifier le nombre de paramètres calculé ci-dessus.",
            "Ajouter `validation_split=0.1` à `fit` et tracer les courbes de coût. À partir de quelle époque le modèle sur-apprend-il ?",
            "Afficher la matrice de confusion sur le test et identifier les deux chiffres les plus souvent confondus.",
        ],
    },
]


def md(source, cell_id):
    return {"cell_type": "markdown", "id": cell_id, "metadata": {},
            "source": source.strip("\n").splitlines(keepends=True)}


def clean_cell(cell, cell_id):
    cell = copy.deepcopy(cell)
    cell["id"] = cell_id
    cell["metadata"] = {k: v for k, v in cell.get("metadata", {}).items() if k == "tags"}
    if cell["cell_type"] == "code":  # keep outputs saved in the notebook
        cell.setdefault("execution_count", None)
        cell.setdefault("outputs", [])
    return cell


def note_markdown(note):
    """Render '### Title\\nbody' as a quoted note block: '> **Note : Title.** body'."""
    if note.lstrip().startswith(">"):
        return note.strip()
    title, _, body = note.strip().partition("\n")
    title = title.lstrip("#").strip()
    if not title.endswith(("?", "!", ".")):
        title += "."
    lines = [f"**Note : {title}**", *body.strip().splitlines()]
    return "\n".join(f"> {line}" if line.strip() else ">" for line in lines)


def code_cells(path, prefix):
    """Cells kept in the TD notebook: video code and user-added cells (generated cells removed)."""
    nb = json.loads(path.read_text(encoding="utf-8"))
    generated = (f"{prefix}-colab", f"{prefix}-intro", f"{prefix}-theory", f"{prefix}-note-",
                 f"{prefix}-stop", f"{prefix}-exercises")
    return [c for c in nb["cells"] if not c.get("id", "").startswith(generated)]


def build(index, session):
    folder = COURSE / "td" / session["folder"]
    out = folder / f"TD{index:02d}-code.ipynb"
    prefix = f"dl-td{index:02d}"
    source = {"cells": code_cells(out, prefix)}
    if not source["cells"]:
        raise ValueError(f"{out}: no code cells found")
    colab = f"{REPO_URL}/{out.relative_to(ROOT).as_posix()}"

    cells = [
        md(f"[![Ouvrir dans Google Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab})", f"{prefix}-colab"),
        md(f"# TD {index:02d} : {session['title']}\n\n**Objectif :** {session['goal']}\n\n"
           f"Source : notebook `{session['source']}` de la série *Deep Learning* de MachineLearnia. "
           "Exécuter les cellules dans l'ordre ; les encadrés **Note** relient chaque fonction à son équation.",
           f"{prefix}-intro"),
        md(session["summary"], f"{prefix}-theory"),
    ]

    pending = dict(session["notes"])
    for cell in source["cells"]:
        text = "".join(cell.get("source", []))
        if "colab-badge" in text:
            continue
        if session.get("stop_at") and text.strip().startswith(session["stop_at"]):
            cells.append(md("> L'exercice *Chat vs Chien* de la vidéo est traité au TD02.", f"{prefix}-stop"))
            break
        if cell["cell_type"] == "code" and not text.strip():
            continue
        for marker in list(pending):
            if marker in text:
                notes = pending.pop(marker)
                for note in notes if isinstance(notes, list) else [notes]:
                    cells.append(md(note_markdown(note), f"{prefix}-note-{len(cells):03d}"))
        cells.append(clean_cell(cell, f"{prefix}-cell-{len(cells):03d}"))

    if pending:
        raise ValueError(f"{session['folder']}: markers not found {list(pending)}")
    if session.get("stop_at"):
        cells.append(md("> L'exercice *Chat vs Chien* de la vidéo est traité au TD02.", f"{prefix}-stop"))

    cells.append(md("## Exercices\n\n" + "\n".join(f"{n}. {q}" for n, q in enumerate(session["exercises"], 1)),
                    f"{prefix}-exercises"))

    notebook = {
        "cells": cells,
        "metadata": {
            "colab": {"provenance": [], "toc_visible": True},
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    out.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return out


def main():
    for index, session in enumerate(SESSIONS, start=1):
        print("Created", build(index, session).relative_to(ROOT))


if __name__ == "__main__":
    main()
