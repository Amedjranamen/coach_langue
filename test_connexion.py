"""
test_connexion.py
------------------
Petit script pour verifier, en dehors de Streamlit, que la cle API Gemini
fonctionne correctement. A lancer avec : python test_connexion.py

Binome 1 - G5 (DAR B, Groupe 3)
"""

from agent import run_agent

if __name__ == "__main__":
    print("Test de connexion a l'API Gemini...")

    try:
        reponse = run_agent(
            system_prompt="Tu es un assistant de test. Reponds en une seule phrase.",
            user_prompt="Dis bonjour et confirme que la connexion fonctionne.",
        )
        print("\nConnexion reussie. Reponse de l'agent :\n")
        print(reponse)

    except Exception as error:
        print("\nEchec de la connexion :")
        print(error)
