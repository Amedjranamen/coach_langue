"""
agent.py
--------
Binome 1 (G5 - DAR B, Groupe 3) : Setup & Backend API

Ce module gere l'appel a l'API Gemini pour le Projet 3 : Agent IA coach de langue.
Contrairement au Projet 0 (qui propose un choix entre Gemini et OpenAI), notre
groupe n'implemente QUE Gemini, conformement a l'attribution G5.

Reference : Projet 0 fourni par l'enseignant (fonction _run_gemini).
"""

import os
from dotenv import load_dotenv

# Imports globaux pour éviter les problèmes de portée (UnboundLocalError)
try:
    from google import genai
    from google.genai import types
except ImportError as err:
    genai = None
    types = None

load_dotenv()

MODEL_NAME = "gemini-2.5-flash"


def run_agent(system_prompt, user_prompt):
    """
    Appelle le modele Gemini avec un prompt systeme et un prompt utilisateur,
    et renvoie le texte de la reponse.

    Leve une exception explicite si la cle API est absente ou invalide,
    afin que app.py puisse l'afficher proprement a l'utilisateur.
    """
    if genai is None or types is None:
        raise ImportError(
            "La bibliotheque google-genai n'est pas installee. "
            "Executez : pip install google-genai"
        )

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "La cle GEMINI_API_KEY est absente. "
            "Verifiez vos variables d'environnement sur Render ou dans le fichier .env."
        )

    try:
        # Timeout explicite (en millisecondes) pour eviter un blocage
        # reseau indefini : au-dela de 30s sans reponse, on abandonne
        client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=30000),
        )

        full_prompt = f"""
Instructions de l'agent :
{system_prompt}

Demande de l'utilisateur :
{user_prompt}
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=full_prompt,
        )

        if not response or not response.text:
            raise RuntimeError("La reponse de l'API est vide.")

        return response.text

    except Exception as error:
        raise RuntimeError(f"Erreur lors de l'appel a l'API : {error}") from error