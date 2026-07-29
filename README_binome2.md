# Binôme 2 — Prompts & Réglages (G5, Projet 3 : Agent IA coach de langue)

## Ce qui a été fait

Notre rôle est de définir, tester et affiner les instructions (prompts) données à l'agent IA, ainsi que ses réglages de génération. Pour cela, nous avons mis en place un environnement de travail propre et isolé :

-   **`prompts.py`** : Ce nouveau fichier centralise tous les "prompts système". Au lieu de les écrire directement dans le code de l'application, nous les stockons ici.
    -   **Avantages** : Facilite la modification, la comparaison et le versionnage des prompts sans toucher à la logique de l'application.
    -   **Structure** : Chaque prompt est une constante Python, et un dictionnaire `SYSTEM_PROMPTS` permet d'y accéder facilement par un nom clé (ex: `"correction"`).

-   **`test_prompts.py`** : Ce script est notre "laboratoire". Il permet de tester un prompt spécifique avec une phrase utilisateur et des réglages précis, directement dans le terminal.
    -   **Utilisation** : Il suffit de modifier les variables de configuration en haut du fichier et de l'exécuter. La réponse de l'agent s'affiche, permettant une validation rapide.

-   **Modification de `agent.py`** : La fonction `run_agent` a été légèrement modifiée pour supporter notre travail :
    -   Elle accepte maintenant un paramètre optionnel `generation_config` pour passer des réglages comme la `temperature`.
    -   Elle utilise la méthode `system_instruction` de l'API Gemini, qui est la manière recommandée de séparer les instructions de fond de la question de l'utilisateur.

## Comment tester et travailler sur les prompts

1.  **Ajouter/Modifier un prompt** :
    -   Ouvrez `prompts.py`.
    -   Modifiez un prompt existant (ex: `PROMPT_CORRECTION_BASE`) ou ajoutez-en un nouveau.
    -   Si vous en ajoutez un nouveau, n'oubliez pas de l'ajouter au dictionnaire `SYSTEM_PROMPTS`.

2.  **Tester le prompt** :
    -   Ouvrez `test_prompts.py`.
    -   Dans la section `CONFIGURATION DU TEST`, choisissez le prompt à tester, la phrase utilisateur et les réglages.
    -   Exécutez le script :
        ```bash
        python test_prompts.py
        ```
    -   Analysez la réponse de l'agent dans le terminal. Répétez jusqu'à obtenir le résultat souhaité.

## Pour les autres binômes

-   **Binôme 3 (Interface)** et **Binôme 4 (Historique)** : Pour utiliser un de nos prompts, importez le dictionnaire et passez le prompt désiré à la fonction `run_agent`.

    ```python
    # Exemple d'utilisation dans app.py
    from agent import run_agent
    from prompts import SYSTEM_PROMPTS

    # ... dans votre logique d'application ...
    user_input = "Je veux une correction"
    system_prompt = SYSTEM_PROMPTS["correction"]
    # Vous pouvez aussi passer des réglages
    settings = {"temperature": 0.3}

    response = run_agent(system_prompt, user_input, generation_config=settings)
    # ... afficher la réponse ...
    ```