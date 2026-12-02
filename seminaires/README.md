# Séminaires

[← Retour à l'accueil](../README.md)

Notes manuscrites prises lors de séminaires de recherche, complémentaires aux deux parcours.

| Séminaire | Notes | Thèmes |
|---|---|---|
| AI-powered AI | [seminaire-ai-powered-ai.pdf](seminaire-ai-powered-ai.pdf) (7 p.) | Algorithmes augmentés par l'apprentissage, prédictions non fiables d'un oracle (e.g., LLM), consistance, robustesse, régularité, front de Pareto, enchères au premier prix |

## AI-powered AI

Un oracle (e.g., un LLM) fournit une prédiction $\hat y$ (réponse provisoire) à un algorithme qui prend la décision finale. La prédiction n'offre aucune garantie d'erreur : l'algorithme doit en tirer parti lorsqu'elle est juste et rester sûr lorsqu'elle est fausse.

- **Erreur et courbe de garantie :** pour une instance $I$, l'erreur $\eta(I, \hat y) \geq 0$ vaut 0 si la prédiction est parfaite, et $g(\eta) = \sup \{ \mathrm{Alg}(I, \hat y) / \mathrm{OPT}(I) : \eta(I, \hat y) \leq \eta \}$.
- **Propriétés :** consistance $g(0) \leq c$, robustesse $\sup_\eta g(\eta) \leq r$, régularité $g(\eta) \leq \min\{c + L\eta, r\}$.
- **Exemple de la recherche :** partir de l'emplacement suggéré puis élargir la recherche (galop) coûte $O(\log \eta)$ au lieu de $O(\log n)$.
- **Compromis :** consistance et robustesse ne peuvent être optimales simultanément ; les algorithmes atteignables forment un front de Pareto qui dépend de la situation.
- **Enchères au premier prix :** suivre la prédiction (consistance), l'ignorer (robustesse) ou mélanger les deux stratégies avec une probabilité $\lambda$ ; une prédiction protégée prévoit un repli sûr.
