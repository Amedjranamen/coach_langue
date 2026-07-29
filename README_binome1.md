# Binôme 1 — Setup & Backend API (G5, Projet 3 : Agent IA coach de langue)

## Ce qui a été fait

- **Structure du dépôt** créée pour le projet.
- **`.env`** : contient `GEMINI_API_KEY` (clé fournie par le groupe). Ce fichier ne doit **jamais**
  être poussé sur GitHub — il est listé dans `.gitignore`.
- **`.gitignore`** : exclut `.env`, `__pycache__/`, `*.pyc`, ainsi que les environnements virtuels.
- **`requirements.txt`** : dépendances limitées à Gemini (`streamlit`, `python-dotenv`, `google-genai`) —
  pas d'OpenAI, puisque G5 traite uniquement l'API Gemini.
- **`agent.py`** : fonction `run_agent(system_prompt, user_prompt)` adaptée du Projet 0, mais :
  - simplifiée pour n'utiliser que Gemini (pas de paramètre `provider`) ;
  - gère l'absence de clé API (`ValueError` explicite) ;
  - gère l'absence de la librairie `google-genai` (`ImportError` explicite) ;
  - gère toute erreur d'appel réseau/API (`RuntimeError` avec message clair) ;
  - modèle utilisé : `gemini-2.5-flash`.
- **`test_connexion.py`** : script indépendant de Streamlit pour vérifier rapidement que la clé API
  fonctionne, sans avoir à lancer toute l'interface.

## Comment tester

```bash
pip install -r requirements.txt
python test_connexion.py
```

Si tout est correct, le script affiche la réponse de l'agent. Sinon, il affiche le message d'erreur
renvoyé par `agent.py` (clé absente, librairie manquante, erreur réseau, etc.).

## ⚠️ Sécurité de la clé API

- La clé présente dans `.env` est celle du groupe : **à ne partager qu'en interne**, jamais dans un
  commit Git, une capture d'écran publique ou le README final.
- Avant de pousser le dépôt sur GitHub, vérifiez avec `git status` que `.env` n'apparaît jamais
  dans les fichiers suivis.
- Si la clé venait à fuiter (dépôt public, capture partagée...), il faudra la révoquer et en
  générer une nouvelle dans Google AI Studio.

## Pour les autres binômes

- **Binôme 2 (Prompts)** : importer `run_agent` depuis `agent.py` dans `prompts.py`/`app.py` — la
  signature est `run_agent(system_prompt, user_prompt)`, pas besoin de gérer Gemini/OpenAI.
- **Binôme 3 (Interface)** et **Binôme 4 (Historique)** : `agent.py` est prêt à être appelé depuis
  `app.py` ; toute erreur remonte sous forme d'exception (`ValueError`, `ImportError`, `RuntimeError`)
  à capturer avec un `try/except` dans l'interface.
