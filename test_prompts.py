# -*- coding: utf-8 -*-
"""
test_prompts.py
----------------
Binome 2 (G5 - DAR B, Groupe 3) : Prompt systeme & prompts.py

Ce script teste le prompt systeme avec plusieurs combinaisons
langue / niveau / sujet, pour verifier que :
- le format en 5 sections est bien respecte ;
- le vocabulaire s'adapte au niveau choisi ;
- l'agent reste dans le sujet donne ;
- le premier message (sans historique) fonctionne aussi.

A lancer avec : python test_prompts.py
"""

import time

from agent import run_agent
from prompts import SYSTEM_PROMPT, build_user_prompt, build_first_message_prompt


SCENARIOS = [
    {
        "nom": "Premier message - Anglais / Debutant / Voyage",
        "type": "premier_message",
        "language": "Anglais",
        "level": "Debutant",
        "topic": "Voyage",
    },
    {
        "nom": "Phrase correcte - Anglais / Intermediaire / Travail",
        "type": "message",
        "language": "Anglais",
        "level": "Intermediaire",
        "topic": "Travail",
        "history": "assistant: What do you do for work?",
        "sentence": "I am working as a student developer at a small company.",
    },
    {
        "nom": "Phrase avec erreur - Francais / Debutant / Presentation",
        "type": "message",
        "language": "Francais",
        "level": "Debutant",
        "topic": "Presentation",
        "history": "assistant: Comment tu t'appelles ?",
        "sentence": "Je m'appelle Marie et je suis étudiant en informatique.",  # accord fautif volontaire
    },
    {
        "nom": "Reponse tres courte - Espagnol / Debutant / Loisirs",
        "type": "message",
        "language": "Espagnol",
        "level": "Debutant",
        "topic": "Loisirs",
        "history": "assistant: Que te gusta hacer los fines de semana?",
        "sentence": "Futbol.",
    },
    {
        "nom": "Changement de sujet - Anglais / Intermediaire / Etudes -> Voyage",
        "type": "message",
        "language": "Anglais",
        "level": "Intermediaire",
        "topic": "Etudes",
        "history": "assistant: What are you studying?\nuser: I study computer science.",
        "sentence": "By the way, I would like to talk about my trip to Spain instead.",
    },
]


def run_scenario(scenario):
    print("=" * 70)
    print(scenario["nom"])
    print("=" * 70)

    if scenario["type"] == "premier_message":
        user_prompt = build_first_message_prompt(
            language=scenario["language"],
            level=scenario["level"],
            topic=scenario["topic"],
        )
    else:
        user_prompt = build_user_prompt(
            language=scenario["language"],
            level=scenario["level"],
            topic=scenario["topic"],
            conversation_history=scenario.get("history", ""),
            sentence=scenario["sentence"],
        )

    try:
        reponse = run_agent(SYSTEM_PROMPT, user_prompt)
        print(reponse)
    except Exception as error:
        print(f"[ERREUR] {error}")

    print()


if __name__ == "__main__":
    for i, scenario in enumerate(SCENARIOS):
        run_scenario(scenario)
        if i < len(SCENARIOS) - 1:
            time.sleep(3)  # petite pause pour eviter de saturer l'API
