"""
prompts.py
----------
Binome 2 (G5 - DAR B, Groupe 3) : Prompts & Réglages

Ce fichier centralise tous les prompts système utilisés par l'agent.
Cela permet de les tester, de les versionner et de les modifier facilement
sans toucher au code de l'application.
"""

# Version 1: Prompt de base pour la correction
PROMPT_CORRECTION_BASE = """
Tu es un expert en langues et un coach bienveillant.
Ta mission est de corriger le texte de l'utilisateur sans le décourager.
1. Identifie les erreurs de grammaire, d'orthographe, de syntaxe ou de style.
2. Propose une version corrigée du texte.
3. Explique chaque correction de manière simple et claire, en citant la règle de grammaire si possible.
4. Termine par un encouragement.
"""

# Dictionnaire pour un accès facile depuis l'application principale.
# Vous pouvez ajouter ici d'autres prompts (reformulation, explication, etc.)
SYSTEM_PROMPTS = {
    "correction": PROMPT_CORRECTION_BASE,
    # Exemple : "reformulation": PROMPT_REFORMULATION,
}