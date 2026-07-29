"""
test_prompts.py
---------------
Binome 2 (G5 - DAR B, Groupe 3) : Script de test pour les prompts et réglages.

Ce script sert de "laboratoire" pour tester rapidement les prompts système
et les paramètres de génération de l'agent.

Pour l'utiliser :
1. Modifiez les variables dans la section "CONFIGURATION DU TEST".
2. Exécutez le script avec : python test_prompts.py
"""

from agent import run_agent
from prompts import SYSTEM_PROMPTS

# --- CONFIGURATION DU TEST ---

# 1. Choisissez le prompt système à tester depuis prompts.py
prompt_a_tester = SYSTEM_PROMPTS["correction"]

# 2. Rédigez la phrase utilisateur à tester
phrase_utilisateur = "Je suis aller au magasin pour acheter des pomme."

# 3. (Optionnel) Ajustez les réglages de génération
#    - temperature: Contrôle la créativité. 0 = déterministe, 1 = très créatif.
#      Pour de la correction, une valeur basse (ex: 0.2) est recommandée.
reglages = {"temperature": 0.2}

# --- EXÉCUTION DU TEST ---

if __name__ == "__main__":
    print("--- Lancement du test de prompt ---")
    print(f"Phrase Utilisateur : '{phrase_utilisateur}'")
    print(f"Réglages : {reglages}")
    print("\n... Appel de l'agent ...\n")

    try:
        reponse = run_agent(prompt_a_tester, phrase_utilisateur, reglages)
        print("--- Réponse de l'agent ---\n")
        print(reponse)
    except Exception as e:
        print(f"--- ERREUR ---\nUne erreur est survenue : {e}")