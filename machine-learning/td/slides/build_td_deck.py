#!/usr/bin/env python3
"""Build course-wide and per-session TD presentations and notebooks."""

import copy
import json
from pathlib import Path
import re

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt


COURSE = Path(__file__).resolve().parents[2]
ROOT = COURSE.parent
OUT = Path(__file__).with_name("TD-Python-Machine-Learning.pptx")
TD_SLUGS = [
    "variables-fonctions",
    "conditions-boucles",
    "collections",
    "modules-objets",
    "numpy-indexation",
    "calcul-statistiques",
    "visualisation",
    "pandas-exploration",
    "series-temporelles",
    "apprentissage-supervise",
    "validation-pretraitement",
    "apprentissage-non-supervise",
]
BLUE = RGBColor(18, 75, 119)
CYAN = RGBColor(33, 133, 190)
GOLD = RGBColor(225, 166, 35)
GREEN = RGBColor(101, 153, 95)
INK = RGBColor(39, 55, 69)
MUTED = RGBColor(91, 108, 121)
PALE = RGBColor(243, 247, 250)
WHITE = RGBColor(255, 255, 255)
LIGHT_BLUE = RGBColor(234, 243, 250)
LIGHT_GOLD = RGBColor(255, 247, 226)


SESSIONS = [
    {
        "title": "Variables, types et fonctions",
        "notebooks": ["02 - Variables et Fonctions.ipynb"],
        "goal": "Décrire le contrat d'une fonction et vérifier son résultat.",
        "concepts": ["Valeur et type", "Paramètre et argument", "Valeur retournée"],
        "activity": [
            "Tracer les valeurs d'un calcul avant et après chaque affectation.",
            "Écrire une fonction de conversion avec une entrée et une sortie explicites.",
            "Tester un cas ordinaire, une entrée vide et une valeur limite.",
        ],
        "deliverable": "Une fonction testée et une courte justification de ses cas limites.",
        "diagram": ["Entrées", "Fonction", "Résultat"],
        "notes": "Demander aux étudiants de distinguer l'affichage d'une valeur retournée. Faire formuler le contrat avant d'écrire le corps de la fonction.",
    },
    {
        "title": "Conditions, boucles et algorithmes",
        "notebooks": ["03 - Structures de Controles.ipynb", "07 - Built-in Functions.ipynb"],
        "goal": "Expliquer le flot de contrôle et argumenter la terminaison d'une boucle.",
        "concepts": ["Branchement", "Itération", "Condition d'arrêt"],
        "activity": [
            "Résoudre un problème de comptage avec un accumulateur.",
            "Tracer l'état des variables à chaque itération.",
            "Comparer l'algorithme à une fonction native et tester les cas limites.",
        ],
        "deliverable": "Un algorithme annoté avec sa condition d'arrêt et deux tests.",
        "diagram": ["Entrée", "Condition", "Action / sortie"],
        "notes": "Faire expliciter l'invariant de boucle et la progression qui garantit la terminaison. Ne pas optimiser avant de valider le raisonnement.",
    },
    {
        "title": "Collections et transformations",
        "notebooks": [
            "04 - Structures de données (Listes et Tuples).ipynb",
            "05 - Dictionnaires.ipynb",
            "06 - List Comprehension.ipynb",
        ],
        "goal": "Choisir une collection adaptée et décomposer une transformation.",
        "concepts": ["Séquence", "Dictionnaire", "Filtrage et transformation"],
        "activity": [
            "Représenter un ensemble d'observations sous une forme adaptée.",
            "Construire un décompte par catégorie.",
            "Vérifier doublons, ordre, type et taille avant et après transformation.",
        ],
        "deliverable": "Une transformation de collection testée sur un petit exemple.",
        "diagram": ["Données", "Filtrer", "Transformer", "Résumé"],
        "notes": "Discuter pourquoi une clé de dictionnaire peut clarifier un comptage. Vérifier la lisibilité des compréhensions proposées.",
    },
    {
        "title": "Modules et programmation orientée objet",
        "notebooks": ["08 - Modules de Bases.ipynb", "09 - Programmation Orientée Objet.ipynb"],
        "goal": "Modéliser un objet par son état et ses comportements.",
        "concepts": ["Module", "Attribut", "Méthode"],
        "activity": [
            "Choisir un objet concret et lister ses propriétés observables.",
            "Associer les actions à des méthodes cohérentes.",
            "Tester une instance et expliquer un changement d'état.",
        ],
        "deliverable": "Un petit modèle objet documenté et un exemple d'utilisation.",
        "diagram": ["Objet", "Attributs", "Actions"],
        "notes": "Partir d'un objet familier (par exemple un stylo). Faire distinguer attributs descriptifs et opérations qui modifient l'état.",
    },
    {
        "title": "NumPy : tableaux et sélection",
        "notebooks": [
            "10 - Numpy (les Bases).ipynb",
            "11 - Numpy  Indexing Slicing Boolean Indexing.ipynb",
        ],
        "goal": "Lire la forme d'un tableau et sélectionner des observations sans ambiguïté.",
        "concepts": ["ndarray", "Axes et forme", "Masque booléen"],
        "activity": [
            "Créer un tableau dont les axes ont une interprétation documentée.",
            "Sélectionner lignes ou colonnes avec indices et masques.",
            "Vérifier la forme et les valeurs sélectionnées.",
        ],
        "deliverable": "Une sélection reproductible accompagnée d'une explication des axes.",
        "diagram": ["Tableau", "Masque", "Sous-ensemble"],
        "notes": "Demander systématiquement la forme du résultat. Utiliser un tableau minuscule au tableau pour rendre visible l'indexation.",
    },
    {
        "title": "Calcul numérique et statistiques",
        "notebooks": [
            "12 - Numpy Maths et Statistiques.ipynb",
            "13 - Numpy Broadcasting.ipynb",
            "16 - Scipy.ipynb",
        ],
        "goal": "Interpréter une opération vectorisée en respectant dimensions et unités.",
        "concepts": ["Statistique descriptive", "Broadcasting", "Optimisation numérique"],
        "activity": [
            "Calculer des résumés statistiques sur les axes choisis.",
            "Centrer ou transformer des variables avec NumPy.",
            "Contrôler le résultat sur un exemple calculable à la main.",
        ],
        "deliverable": "Un calcul documenté avec dimensions, unités et interprétation.",
        "diagram": ["Tableau X", "Statistique", "Transformation", "Contrôle"],
        "notes": "Vérifier que la classe sait quel axe résumer. Interroger le sens de la moyenne et la sensibilité aux valeurs extrêmes.",
    },
    {
        "title": "Visualisation avec Matplotlib",
        "notebooks": [
            "14 - Matplotlib (les Bases).ipynb",
            "15 - Matplotlib Top Graphiques.ipynb",
        ],
        "goal": "Choisir un graphique adapté à une question et le rendre interprétable.",
        "concepts": ["Figure et axes", "Encodage visuel", "Légende et unités"],
        "activity": [
            "Formuler la question à laquelle la figure doit répondre.",
            "Choisir un graphique et expliciter ses encodages.",
            "Ajouter titre, unités, légende et une phrase d'interprétation.",
        ],
        "deliverable": "Une figure légendée et une interprétation limitée aux données.",
        "diagram": ["Question", "Graphique adapté", "Interprétation"],
        "notes": "Faire critiquer une figure sans titre ou avec axes ambigus. Rappeler qu'une association visuelle ne démontre pas une causalité.",
    },
    {
        "title": "Pandas et analyse exploratoire",
        "notebooks": ["17 - Pandas (les Bases).ipynb", "27 - Exploratory Data Analysis.ipynb"],
        "goal": "Produire un diagnostic traçable de la qualité et de la structure d'une table.",
        "concepts": ["DataFrame", "Valeurs manquantes", "Groupby et distributions"],
        "activity": [
            "Décrire dimensions, types et valeurs manquantes.",
            "Comparer une variable selon un groupe.",
            "Énoncer une règle de nettoyage puis en discuter les conséquences.",
        ],
        "deliverable": "Un tableau de diagnostic et deux constats descriptifs argumentés.",
        "diagram": ["Table brute", "Contrôles", "Nettoyage", "Diagnostic"],
        "notes": "Le classeur Titanic est au format ancien .xls; si le moteur de lecture manque dans Colab, installer xlrd puis relancer la cellule.",
    },
    {
        "title": "Séries temporelles et distributions",
        "notebooks": [
            "18 - Pandas et Séries Temporelles.ipynb",
            "19 - Seaborn.ipynb",
        ],
        "goal": "Comparer des évolutions et distributions en respectant l'index et l'échelle.",
        "concepts": ["Index temporel", "Rééchantillonnage", "Distribution"],
        "activity": [
            "Vérifier l'index, la fréquence et les périodes absentes.",
            "Comparer deux séries à une granularité explicitée.",
            "Décrire une distribution en précisant effectif et dispersion.",
        ],
        "deliverable": "Une figure temporelle et une comparaison descriptive.",
        "diagram": ["Horodatages", "Rééchantillonner", "Comparer"],
        "notes": "Discuter l'effet du choix de fréquence et des périodes manquantes. Pour une prévision, préserver l'ordre chronologique.",
    },
    {
        "title": "Apprentissage supervisé",
        "notebooks": ["20 - Sklearn (les Bases).ipynb"],
        "goal": "Définir cible, variables et référence avant d'interpréter un modèle.",
        "concepts": ["Régression", "Classification", "Métrique"],
        "activity": [
            "Formuler la cible et le moment où la prédiction serait utilisée.",
            "Créer une séparation entraînement / test.",
            "Comparer un modèle à une référence et analyser les erreurs.",
        ],
        "deliverable": "Un protocole, un score de référence et une limite identifiée.",
        "diagram": ["Données étiquetées", "Entraîner", "Évaluer", "Analyser"],
        "notes": "Vérifier que les variables sont disponibles au moment de la décision. Demander quel coût métier correspond à chaque type d'erreur.",
    },
    {
        "title": "Prétraitement, validation et sélection",
        "notebooks": [
            "21 - Sklearn - Model Selection.ipynb",
            "22 - Sklearn Pre-processing.ipynb",
            "23 - Sklearn Feature Selection.ipynb",
            "28 - Prétraitement de données (Corrigé).ipynb",
        ],
        "goal": "Construire une évaluation qui évite la fuite d'information.",
        "concepts": ["Validation croisée", "Pipeline", "Sélection de variables"],
        "activity": [
            "Identifier les étapes qui apprennent des statistiques.",
            "Placer ces étapes dans une pipeline évaluée par validation.",
            "Comparer un protocole de base et un protocole enrichi.",
        ],
        "deliverable": "Un schéma d'évaluation sans fuite et une métrique justifiée.",
        "diagram": ["Pli train", "Ajuster pipeline", "Pli validation", "Score"],
        "notes": "Insister sur le fait que l'imputation, le scaling et la sélection sont ajustés dans chaque pli. Ne jamais utiliser le test pour choisir le modèle.",
    },
    {
        "title": "Non supervisé, ensembles et synthèse",
        "notebooks": [
            "24 - Sklearn - Apprentissage Non-supervisé.ipynb",
            "25 - Sklearn Ensemble Learning.ipynb",
            "29 - Modelisation.ipynb",
            "Bonus - Pipelines Composites.ipynb",
            "Bonus - Sklearn Imputers.ipynb",
        ],
        "goal": "Comparer des approches et présenter une analyse reproductible.",
        "concepts": ["Clustering", "Ensemble", "Reproductibilité"],
        "activity": [
            "Comparer une segmentation avec une référence interprétable.",
            "Discuter stabilité, échelle et sens des groupes.",
            "Présenter question, protocole, résultat et limite.",
        ],
        "deliverable": "Une synthèse reproductible et une conclusion prudente.",
        "diagram": ["Question", "Méthode", "Validation", "Limites"],
        "notes": "Un score interne de clustering ne prouve pas l'existence de catégories naturelles. Faire expliquer la stabilité et l'usage des groupes.",
    },
]


def add_text(slide, text, x, y, w, h, size=18, color=INK, bold=False, align=None):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(0.06)
    frame.margin_right = Inches(0.06)
    frame.margin_top = Inches(0.03)
    frame.margin_bottom = Inches(0.03)
    para = frame.paragraphs[0]
    para.text = text
    para.font.name = "Aptos"
    para.font.size = Pt(size)
    para.font.bold = bold
    para.font.color.rgb = color
    if align is not None:
        para.alignment = align
    return box


def add_card(slide, x, y, w, h, fill=PALE, line=RGBColor(215, 225, 232)):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = line
    shape.line.width = Pt(1)
    return shape


def add_fade_transition(slide):
    transition = OxmlElement("p:transition")
    transition.set("advClick", "1")
    transition.set("spd", "med")
    transition.append(OxmlElement("p:fade"))
    ext = slide._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}extLst")
    if ext is None:
        slide._element.append(transition)
    else:
        slide._element.insert(list(slide._element).index(ext), transition)


def add_notes(slide, notes):
    slide.notes_slide.notes_text_frame.text = notes


def add_base(prs, section, title, page):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = WHITE
    top = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.14)
    )
    top.fill.solid()
    top.fill.fore_color.rgb = BLUE
    top.line.fill.background()
    add_text(slide, section.upper(), 0.62, 0.29, 8.7, 0.25, 10, CYAN, True)
    add_text(slide, title, 0.62, 0.62, 12.0, 0.62, 25, BLUE, True)
    footer = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.62), Inches(7.10), Inches(12.05), Inches(0.01)
    )
    footer.fill.solid()
    footer.fill.fore_color.rgb = RGBColor(220, 228, 234)
    footer.line.fill.background()
    add_text(slide, "PYTHON & MACHINE LEARNING (SUPPORT DE TD)", 0.66, 7.17, 7.0, 0.18, 8, MUTED)
    add_text(slide, f"{page:02d}", 11.9, 7.14, 0.65, 0.22, 9, MUTED, align=PP_ALIGN.RIGHT)
    add_fade_transition(slide)
    return slide


def add_note_area(slide, prompt):
    add_card(slide, 0.68, 6.04, 11.96, 0.83, fill=LIGHT_GOLD, line=RGBColor(237, 215, 164))
    add_text(slide, "À NOTER", 0.85, 6.14, 1.0, 0.2, 9, GOLD, True)
    add_text(slide, prompt, 1.8, 6.12, 10.5, 0.27, 11, INK)
    add_text(slide, "________________________________________________________________________________________",
             0.86, 6.48, 11.4, 0.2, 10, RGBColor(178, 188, 195))


def add_bullets(slide, bullets, x=0.88, y=1.64, w=6.0, h=3.95, size=18):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(0.03)
    for i, item in enumerate(bullets):
        para = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        para.text = f"({i + 1}) {item}"
        para.level = 0
        para.font.name = "Aptos"
        para.font.size = Pt(size)
        para.font.color.rgb = INK
        para.space_after = Pt(13)


def add_diagram(slide, labels):
    x0, y0, total_w = 7.16, 2.15, 5.25
    gap = 0.13
    n = len(labels)
    w = (total_w - gap * (n - 1)) / n
    colors = [LIGHT_BLUE, LIGHT_GOLD, RGBColor(235, 245, 234), RGBColor(242, 238, 248)]
    for i, label in enumerate(labels):
        x = x0 + i * (w + gap)
        shape = add_card(slide, x, y0, w, 0.85, fill=colors[i % len(colors)])
        shape.adjustments[0] = 0.12
        add_text(slide, label, x + 0.04, y0 + 0.19, w - 0.08, 0.42, 13, BLUE, True,
                 align=PP_ALIGN.CENTER)
        if i < n - 1:
            arrow = slide.shapes.add_shape(
                MSO_SHAPE.CHEVRON, Inches(x + w + 0.01), Inches(y0 + 0.28),
                Inches(gap + 0.08), Inches(0.25)
            )
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = CYAN
            arrow.line.fill.background()


def add_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = BLUE
    add_text(slide, "TRAVAUX DIRIGÉS", 0.82, 0.75, 6.0, 0.4, 14, RGBColor(184, 224, 242), True)
    add_text(slide, "Python pour l'analyse\nde données et le\nmachine learning",
             0.82, 1.48, 10.9, 2.15, 32, WHITE, True)
    add_text(slide, "12 séances (activités guidées et prise de notes intégrée)",
             0.87, 4.12, 10.6, 0.5, 17, WHITE)
    add_text(slide, "Support pédagogique à adapter par l'équipe enseignante",
             0.87, 6.55, 10.8, 0.36, 12, RGBColor(220, 235, 244))
    add_fade_transition(slide)
    add_notes(slide, "Présenter le déroulé CM–pause–TD et rappeler que les notebooks s'appuient sur la série vidéo MachineLearnia. Les modalités institutionnelles doivent être complétées avant diffusion.")


def add_session_intro(prs, index, session, page):
    slide = add_base(prs, f"Séance {index:02d} : Objectif et modèle", session["title"], page)
    add_text(slide, "À LA FIN DE CETTE SÉQUENCE", 0.87, 1.55, 5.5, 0.25, 10, CYAN, True)
    add_text(slide, session["goal"], 0.87, 1.92, 5.55, 0.94, 20, INK, True)
    add_text(slide, "Notions mobilisées", 0.9, 3.19, 5.4, 0.28, 12, MUTED, True)
    add_bullets(slide, session["concepts"], x=0.9, y=3.55, w=5.7, h=1.8, size=16)
    add_text(slide, "SCHÉMA DE RAISONNEMENT", 7.17, 1.62, 5.0, 0.25, 10, CYAN, True)
    add_diagram(slide, session["diagram"])
    add_text(slide, "Décrire chaque étape avant de coder.", 7.2, 3.25, 5.0, 0.34, 13, MUTED)
    add_note_area(slide, "Question, hypothèse ou vocabulaire à retenir :")
    add_notes(
        slide,
        f"Objectif : {session['goal']}\n"
        f"Notions : {', '.join(session['concepts'])}.\n"
        f"Faire verbaliser le schéma avant le passage au notebook.\n"
        f"Source TD : {', '.join(session['notebooks'])}.\n"
        "La série vidéo source est indiquée dans COURSE-PLAN.md.",
    )


def add_activity(prs, index, session, page):
    slide = add_base(prs, f"Séance {index:02d} : Activité guidée", "Consigne, étapes et production", page)
    add_text(slide, "À FAIRE EN BINÔME OU EN PETIT GROUPE", 0.88, 1.53, 7.0, 0.28, 10, CYAN, True)
    add_bullets(slide, session["activity"], x=0.9, y=1.94, w=7.1, h=3.72, size=17)
    add_card(slide, 8.35, 1.82, 4.15, 2.95, fill=LIGHT_BLUE, line=RGBColor(193, 218, 234))
    add_text(slide, "PRODUCTION ATTENDUE", 8.63, 2.10, 3.5, 0.27, 10, CYAN, True)
    add_text(slide, session["deliverable"], 8.63, 2.55, 3.53, 1.35, 18, BLUE, True)
    add_text(slide, "Vérifier (résultat, justification, limite)", 8.63, 4.2, 3.5, 0.38, 11, MUTED)
    add_note_area(slide, "Résultat observé / décision / question restante :")
    add_text(slide, "Notebook(s) : " + ", ".join(session["notebooks"]), 0.89, 5.69, 11.4, 0.23, 9, MUTED)
    add_notes(
        slide,
        "Consigne pour l'enseignant :\n"
        + "\n".join(f"{n}. {task}" for n, task in enumerate(session["activity"], 1))
        + f"\n\nProduction attendue : {session['deliverable']}\n"
        + f"Notebooks sources : {', '.join(session['notebooks'])}\n"
        + f"Point de vigilance : {session['notes']}",
    )


def add_notebook_cell(cell_type, source, cell_id):
    return {
        "cell_type": cell_type,
        "id": cell_id,
        "metadata": {},
        "source": source.splitlines(keepends=True),
        **({"execution_count": None, "outputs": []} if cell_type == "code" else {}),
    }


def build_td_notebook(index, session, folder):
    notebook_path = folder / f"TD{index:02d}-code.ipynb"
    colab_url = (
        "https://colab.research.google.com/github/CNAM-ECE/machine-learning/"
        f"blob/master/{notebook_path.relative_to(ROOT).as_posix()}"
    )
    cells = [
        add_notebook_cell(
            "markdown",
            f"[![Ouvrir dans Google Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab_url})",
            f"td{index:02d}-colab",
        ),
        add_notebook_cell(
            "markdown",
            f"# TD {index:02d} : {session['title']}\n\n"
            f"**Objectif :** {session['goal']}\n\n"
            "Ce notebook rassemble les supports de code associés aux vidéos "
            "MachineLearnia. Exécuter les cellules dans l'ordre et compléter "
            "les exercices avant de consulter les cellules de solution.\n\n"
            "Les fichiers nécessaires sont dans `dataset/`. Pour Google Colab, "
            "suivre les instructions de `machine-learning/td/HOW-TO.md`.",
            f"td{index:02d}-intro",
        )
    ]

    for source_name in session["notebooks"]:
        source_path = folder / source_name
        if not source_path.is_file():
            raise FileNotFoundError(f"TD source notebook not found: {source_path}")
        source_notebook = json.loads(source_path.read_text(encoding="utf-8"))
        cells.append(
            add_notebook_cell(
                "markdown",
                f"## Ressource vidéo : {source_name}",
                f"td{index:02d}-source-{len(cells):03d}",
            )
        )
        for source_cell in source_notebook["cells"]:
            text = "".join(source_cell.get("source", []))
            if "colab.research.google.com/assets/colab-badge" in text:
                continue
            cell = copy.deepcopy(source_cell)
            cell_id = f"td{index:02d}-cell-{len(cells):04d}"
            cell["id"] = cell_id
            cell["metadata"] = {
                key: value
                for key, value in cell.get("metadata", {}).items()
                if key == "tags"
            }
            if cell["cell_type"] == "code":
                cell["execution_count"] = None
                cell["outputs"] = []
            cells.append(cell)

    notebook = {
        "cells": cells,
        "metadata": {
            "colab": {"provenance": [], "toc_visible": True},
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    notebook_path.write_text(
        json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    return notebook_path


def configure_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    prs.core_properties.author = "CNAM-ECE (support pédagogique)"
    return prs


def build_session_presentation(index, session, folder):
    prs = configure_presentation()
    prs.core_properties.title = f"TD {index:02d} : {session['title']}"
    prs.core_properties.subject = "Support de travaux dirigés avec notes pédagogiques"
    add_session_intro(prs, index, session, 1)
    add_activity(prs, index, session, 2)
    path = folder / f"TD{index:02d}-slides.pptx"
    prs.save(path)
    return path


def main():
    prs = configure_presentation()
    prs.core_properties.title = "Python pour l'analyse de données et le machine learning — TD"
    prs.core_properties.subject = "Support universitaire de travaux dirigés avec notes pédagogiques"
    add_cover(prs)
    for index, session in enumerate(SESSIONS, start=1):
        page = 2 + (index - 1) * 2
        add_session_intro(prs, index, session, page)
        add_activity(prs, index, session, page + 1)
        folder = COURSE / "td" / f"td{index:02d}-{TD_SLUGS[index - 1]}"
        folder.mkdir(parents=True, exist_ok=True)
        build_session_presentation(index, session, folder)
        build_td_notebook(index, session, folder)
    prs.save(OUT)
    print(f"Created {OUT} ({len(prs.slides)} slides)")
    print(f"Created per-session presentations and notebooks for {len(SESSIONS)} TDs")


if __name__ == "__main__":
    main()
