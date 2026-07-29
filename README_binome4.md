# Binôme 4 — Historique & logique conversationnelle (G5, Projet 3 : Agent IA coach de langue)

## Ce qui a été fait

Un nouveau module **`conversation.py`** centralise toute la logique de conversation, séparée de
l'affichage (`app.py`) pour rester facile à tester et à maintenir :

### `validate_user_message(sentence, last_user_message=None)`
Validation renforcée par rapport à la version initiale (Binôme 3 ne vérifiait que le vide) :
- message vide ou uniquement des espaces → refusé ;
- message trop long (**> 500 caractères**) → refusé, avec message d'erreur donnant la longueur
  actuelle ;
- **message identique au précédent** envoyé par l'étudiant → refusé (protège contre un
  double-clic accidentel qui enverrait deux fois la même phrase).

### `build_conversation_history_text(messages, max_turns=8)`
Construit l'historique texte envoyé au modèle, mais avec une **fenêtre glissante** : au-delà de
8 tours (16 messages), seuls les échanges les plus récents sont conservés. Cela évite un prompt
qui grossit indéfiniment sur une conversation très longue (coût, lenteur, risque de dépasser la
fenêtre de contexte du modèle), tout en gardant assez de contexte pour rester cohérent.

### Fonctions utilitaires
- `count_exchanges(messages)` : nombre de tours de l'étudiant — affiché dans l'interface comme
  badge **"🗨️ Tour n"** à côté des réglages actifs.
- `get_last_user_message(messages)` : utilisé pour la détection de doublon.
- `is_history_truncated(messages)` : déclenche un petit message d'info dans l'interface
  ("la conversation est longue, seuls les derniers échanges sont transmis") quand la fenêtre
  glissante entre en jeu.

## Changements dans `app.py`

- Import des fonctions de `conversation.py` à la place de la logique inline précédente.
- La saisie utilisateur passe maintenant par `validate_user_message(...)` (au lieu d'un simple
  `if not sentence.strip()`).
- L'historique transmis à `build_user_prompt(...)` passe par `build_conversation_history_text(...)`
  au lieu d'une boucle manuelle sans limite.
- Ajout du badge "Tour n" dans les pills du hero.
- Ajout d'un indicateur "✏️ Message limité à 500 caractères" au-dessus du champ de saisie.

## Tests

**`test_conversation.py`** teste toute la logique **sans appel API** (rapide, gratuit, reproductible) :

```bash
python test_conversation.py
```

Couvre : message vide/espaces, message trop long, limite exacte, doublon détecté, historique
tronqué sur une conversation de 20 tours (vérifie que ce sont bien les *derniers* messages qui
sont gardés, pas les premiers), compteur de tours, récupération du dernier message utilisateur.

Tous les tests passent actuellement (voir sortie du script).

## Pour la suite (Binôme 5 — Tests & README)

- Les scénarios de test manuels du sujet (section 7.5) peuvent maintenant inclure : "conversation
  de plus de 8 tours" pour vérifier le message de troncature, et "envoi du même message deux
  fois" pour vérifier le refus de doublon.
- `MAX_MESSAGE_LENGTH` et `MAX_HISTORY_TURNS` sont des constantes en haut de `conversation.py`,
  faciles à ajuster si besoin (à mentionner dans le README final comme paramètre configurable).
