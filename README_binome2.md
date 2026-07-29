# Binôme 2 — Prompt système & prompts.py (G5, Projet 3 : Agent IA coach de langue)

## Ce qui a été fait

- **`prompts.py`** contient :
  - `SYSTEM_PROMPT` : version affinée du prompt donné dans le sujet (section 7.3). On a ajouté
    un **format de réponse strict en 5 sections** (Réponse naturelle / Correction / Explication /
    Formulation plus naturelle / Question suivante), pour que l'affichage côté interface soit
    prévisible.
  - `build_user_prompt(language, level, topic, conversation_history, sentence)` : construit le
    prompt utilisateur envoyé à chaque tour de conversation.
  - `build_first_message_prompt(language, level, topic)` : prompt spécial pour le tout premier
    message (l'agent se présente et pose la première question, sans rien à corriger).

- **`test_prompts.py`** : 5 scénarios de test couvrant :
  1. Premier message (Anglais/Débutant/Voyage)
  2. Phrase correcte (Anglais/Intermédiaire/Travail)
  3. Phrase avec une erreur d'accord (Français/Débutant/Présentation)
  4. Réponse très courte, un seul mot (Espagnol/Débutant/Loisirs)
  5. Changement de sujet en cours de conversation (Anglais/Intermédiaire)

## Choix de conception

- **Format en 5 sections imposé** : facilite la lecture pour l'étudiant et, si besoin plus tard,
  un parsing automatique côté interface (Binôme 3/4) pour styliser chaque bloc différemment.
- **Adaptation du niveau gérée dans le prompt système**, pas par des prompts différents selon le
  niveau : plus simple à maintenir, un seul `SYSTEM_PROMPT` pour tous les cas.
- **`build_first_message_prompt` séparé** : le premier tour n'a pas de phrase à corriger, donc on
  demande explicitement à l'agent de laisser "-" dans les sections Correction/Explication/
  Formulation, plutôt que de le laisser improviser un format différent.
- **Historique passé en texte brut** (`conversation_history`), au format `role: message` par
  ligne — à construire côté Binôme 4 en parcourant `st.session_state.messages`, exactement comme
  proposé dans le sujet.

## Comment tester

```bash
python test_prompts.py
```

Le script affiche, pour chaque scénario, la réponse complète de l'agent. À vérifier manuellement :
- le format en 5 sections est bien respecté à chaque fois ;
- le vocabulaire est plus simple en "Débutant" qu'en "Intermédiaire" ;
- l'agent reste sur le sujet donné, sauf dans le scénario 5 où il doit suivre le changement de
  sujet demandé par l'étudiant ;
- aucune information inventée sur l'étudiant.

⚠️ Je n'ai pas pu exécuter ce script moi-même (pas d'accès à l'API Gemini depuis mon environnement) :
à lancer et vérifier de votre côté, avec le `agent.py` du Binôme 1 déjà en place dans le dossier.

## Pour les autres binômes

- **Binôme 3 (Interface)** : importer `SYSTEM_PROMPT` uniquement si besoin d'affichage/debug ;
  l'essentiel est d'appeler `build_user_prompt(...)` / `build_first_message_prompt(...)` puis
  `run_agent(SYSTEM_PROMPT, user_prompt)`.
- **Binôme 4 (Historique)** : `conversation_history` doit être construit en concaténant les
  messages de `st.session_state.messages` sous la forme `"role: contenu\n"`, puis passé tel quel
  à `build_user_prompt`.
