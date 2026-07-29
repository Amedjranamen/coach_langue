# Binôme 3 — Interface Streamlit (G5, Projet 3 : Agent IA coach de langue)

## Version haute fidélité à la maquette Stitch "Lumina Language"

`app.py` reproduit la maquette (3 écrans + logo + `DESIGN.md`) au plus près de ce que permet
Streamlit :

### Repris à l'identique
- **Palette exacte** : `#0058bd` / `#734ba1` / `#f7f9ff` / `#f1f4fa` / `#181c20`...
- **En-tête** : flèche retour et icône profil décoratives, titre "✨ Coach de langue" en dégradé
  bleu → violet, effet verre (blur) sticky.
- **Section "Bonjour !"** avec sous-titre et pills de contexte (langue/niveau/sujet).
- **Bulles de chat** : utilisateur en dégradé bleu-violet (coin haut-droit pointu), assistant en
  gris clair avec **avatar rond en dégradé** à gauche (coin haut-gauche pointu), horodatage.
- **Carte de feedback structurée** dans la bulle assistant : réponse naturelle → "Version
  corrigée" (bordure bleue) → "Style naturel" (fond violet clair, italique) → question suivante
  en gras — reproduisant le bloc "BETTER VERSION / NATIVE STYLE" de la maquette.
- **Panneau de réglages (sidebar)** : cartes arrondies avec ombre douce ; langue avec drapeaux ;
  **niveau en segmented control plein** (pilule bleue pleine, comme la maquette) ; **sujets en
  grille 2 colonnes** avec icônes, en **cartes à bordure** (pas en pilule pleine) — le sujet actif
  a une bordure bleue épaisse, exactement comme `.active-topic` dans le code fourni ; bouton
  **"Nouvelle conversation" en dégradé bleu→violet plein**, comme sur la capture d'écran.
- **Illustration du sujet** : un bandeau en dégradé avec une grande icône, affiché uniquement à
  l'écran d'accueil (juste après le message de bienvenue, avant la première réponse de
  l'étudiant) — remplace la photo de la maquette.

### Pourquoi une icône en dégradé plutôt qu'une vraie photo
La maquette utilise une photo de stock (aéroport). Je ne peux pas l'intégrer telle quelle dans
le livrable : ce sont des images protégées par le droit d'auteur, pas d'origine libre de droits
identifiable. Une icône en dégradé (générée en CSS, sans dépendance externe) reproduit l'esprit
visuel — un repère fort par sujet — sans ce risque, et sans lien externe cassable.

### Volontairement non reproduit (décoratif sans fonction réelle)
- micro / synthèse vocale (pas de TTS/STT dans le sujet) ;
- barre de navigation mobile basse (chat / historique / school / settings) — aurait risqué
  d'entrer en conflit visuellement avec la barre de saisie fixe native de Streamlit ;
- suggestions de réponse rapide ("Yes, once." / "No, never.") — demanderaient un appel API
  supplémentaire à chaque tour pour les générer dynamiquement ;
- flèche retour et icône profil : purement visuelles (pas de navigation multi-écrans ni de
  compte utilisateur dans ce projet).

## Comment tester

```bash
streamlit run app.py
```

Vérifiez notamment :
- le dégradé du titre et le fond flouté de l'en-tête au scroll ;
- l'avatar rond devant chaque message de l'agent ;
- la bordure bleue épaisse sur le sujet sélectionné (pas un remplissage plein) vs le niveau qui,
  lui, est bien en pilule pleine ;
- le bouton "Nouvelle conversation" en dégradé ;
- l'illustration qui apparaît seulement à l'accueil et disparaît une fois la conversation lancée ;
- que le format en 4 blocs (réponse / correction / style naturel / question) s'affiche
  correctement même si Gemini varie légèrement la formulation des libellés.

## Pour le Binôme 4

`parse_agent_response()` reste réutilisable si besoin. Structure de session inchangée :
`st.session_state.messages` = liste de dicts `{"role", "content", "time"}`.
