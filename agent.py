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

# Il est préférable d'importer la librairie ici. L'erreur d'importation
# sera levée plus bas si elle n'est pas installée, pour garder la compatibilité.
try:
    import google.generativeai as genai
except ImportError:
    genai = None  # On gérera l'erreur dans la fonction si l'import a échoué.

load_dotenv()

# Le nom du modèle "gemini-3.5-flash" est incorrect.
# "gemini-1.5-flash-latest" pointe vers la version la plus récente et performante du modèle Flash.
MODEL_NAME = "gemini-1.5-flash-latest"


def run_agent(system_prompt, user_prompt, generation_config=None):
    """
    Appelle le modele Gemini avec un prompt systeme et un prompt utilisateur,
    et renvoie le texte de la reponse.

    Accepte une configuration de generation optionnelle pour ajuster des parametres
    comme la "temperature".

    Leve une exception explicite si la cle API est absente ou invalide,
    afin que app.py puisse l'afficher proprement a l'utilisateur.
    """
    if not genai:
        raise ImportError(
            "La bibliotheque google-genai n'est pas installee. "
            "Executez : pip install google-genai"
        )

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(
            "La cle GEMINI_API_KEY est absente. "
            "Verifiez votre fichier .env a la racine du projet."
        )

    try:
        from google import genai
    except ImportError as error:
        raise ImportError(
            "La bibliotheque google-genai n'est pas installee. "
            "Executez : pip install google-genai"
        ) from error

    try:
        from google.genai import types

        # Timeout explicite (en millisecondes) pour eviter un blocage
        # reseau indefini : au-dela de 30s sans reponse, on abandonne
        # proprement plutot que de rester bloque sur le socket.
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

        model = genai.GenerativeModel(
            model_name=MODEL_NAME,
            system_instruction=system_prompt,
            generation_config=generation_config,
        )

        response = model.generate_content(user_prompt)

        if not response.parts:
            raise RuntimeError("La reponse de l'API est vide ou mal formee.")
        return response.text

    except Exception as error:
        # On remonte une erreur claire, geree ensuite dans app.py.
        # Si l'appel bloque tres longtemps avant d'echouer, cela vient
        # generalement d'un souci reseau/proxy/VPN local, pas du code.
        raise RuntimeError(f"Erreur lors de l'appel a l'API Gemini : {error}") from error
