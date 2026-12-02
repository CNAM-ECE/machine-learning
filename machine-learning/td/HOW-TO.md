# Guide d'utilisation

[← Retour au plan du cours](../README.md)

## 1. Ouvrir un notebook de TD dans Google Colab

1. Dans le [tableau des séances](README.md), ouvrir le notebook correspondant.
2. Dans GitHub, utiliser **Open in Colab** si le bouton est disponible, ou copier
   l'URL du notebook dans `https://colab.research.google.com/`.
3. Dans Colab, sélectionner **Fichier → Enregistrer une copie dans Drive** avant
   de travailler.
4. Exécuter les cellules dans l'ordre avec **Maj + Entrée**. Lire la consigne
   avant d'exécuter une cellule de solution.

Certains notebooks téléchargent des bibliothèques ou des données à l'exécution;
une connexion Internet peut donc être nécessaire. Les jeux de données externes
peuvent changer ou devenir momentanément indisponibles.

### Jeux de données locaux

Chaque jeu de données se trouve dans le dossier `dataset/` du TD qui l'utilise.
Ouvrir le notebook depuis le dépôt conserve ainsi les chemins relatifs :

- TD06, Scipy : `td/td06-calcul-statistiques/dataset/bacteria.png`
- TD08, Pandas : `td/td08-pandas-exploration/dataset/titanic3.xls`
- TD09, séries temporelles :
  `td/td09-series-temporelles/dataset/btc-eur.csv` et
  `td/td09-series-temporelles/dataset/eth-eur.csv`
- TD11, prétraitement :
  `td/td11-validation-pretraitement/dataset/dataset.csv` et
  `td/td11-validation-pretraitement/dataset/dataset.xlsx`

Dans Colab, téléverser le dossier `dataset/` correspondant à côté du notebook
ou conserver l'arborescence complète du dépôt avant d'exécuter les cellules.

Le notebook Pandas lit un ancien classeur Excel `.xls`; si Colab indique qu'un
moteur Excel manque, exécuter `!pip install xlrd`, puis relancer la cellule de
lecture.

## 2. Présentation des TD

Chaque dossier `tdNN-*` contient les notebooks sources, la présentation
PowerPoint et le notebook de code assemblé de la même séance. Pour utiliser
une présentation dans Google Slides, importer son fichier `.pptx` depuis
**Fichier → Importer des diapositives** ou
le téléverser sur Google Drive puis choisir **Ouvrir avec Google Slides**.
Vérifier les polices et transitions après l'importation, car leur rendu peut
varier selon le logiciel.

Les notes du présentateur contiennent des indications pour l'enseignant; chaque
diapositive comporte également un espace de notes pour les étudiants. Une
présentation complète des 12 séances est aussi disponible dans
`machine-learning/td/slides/TD-Python-Machine-Learning.pptx`.

Pour reconstruire le PowerPoint :

```bash
python -m pip install -r machine-learning/td/slides/requirements.txt
python machine-learning/td/slides/build_td_deck.py
```

Le script reconstruit le fichier PowerPoint complet et les 12 paires de
supports individuels (présentation et notebook). Les notebooks rassemblent les
cellules de code des sources vidéo et retirent les sorties enregistrées. Les
présentations utilisent des transitions en fondu et une progression par étapes;
elles ne dépendent pas d'un service Google Slides.

## 3. Compiler les diapositives du CM

Le cours magistral est écrit avec Beamer. Depuis la racine du dépôt, compiler
avec une distribution LaTeX contenant Beamer et TikZ :

```bash
latexmk -pdf -cd machine-learning/lecture/slides/course-lectures.tex
```

Les sources du diagramme restent modifiables dans diagrams.net / draw.io :
ouvrir `machine-learning/lecture/diagrams/python-data-workflow.drawio`, puis exporter une image
ou un PDF si nécessaire.

## 4. Icônes Flaticon et droits d'utilisation

Les diagrammes de cours privilégient les formes vectorielles natives, éditables
et lisibles en impression. Pour ajouter une icône décorative, rechercher une
icône sur [Flaticon](https://www.flaticon.com/), vérifier les conditions de la
licence associée à l'icône et télécharger son SVG ou PNG depuis le compte
autorisé. Ajouter l'attribution demandée par la licence dans les crédits de la
diapositive et conserver la source de l'icône dans les notes du diagramme.

Ne pas intégrer une icône Flaticon sans vérifier ses droits et son attribution.
Le diagramme draw.io fourni est autonome et n'intègre pas d'image externe.

## 5. Adaptation institutionnelle

Avant la diffusion, compléter dans `machine-learning/lecture/COURSE-PLAN.md` le diplôme, le
semestre, l'année, le responsable, les ECTS et les règles d'évaluation. Les
durées et acquis proposés sont un cadre pédagogique à faire valider par l'équipe
responsable de la formation.
