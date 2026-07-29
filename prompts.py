# -*- coding: utf-8 -*-
"""
prompts.py
----------
Binome 2 (G5 - DAR B, Groupe 3) : Prompt systeme & prompts.py

Ce module contient :
- SYSTEM_PROMPT : le prompt systeme de l'agent "coach de langue" ;
- build_user_prompt(...) : une fonction qui construit le prompt utilisateur
  envoye a chaque tour de conversation, a partir de la langue, du niveau,
  du sujet, de l'historique et du dernier message de l'etudiant.

Reference : sujet du Projet 3 (section 7.3) + Projet 0 fourni par l'enseignant.
"""

# ---------------------------------------------------------------------------
# Prompt systeme
# ---------------------------------------------------------------------------
# Version affinee par rapport au prompt de base du sujet : on impose un
# format de reponse structure en 5 blocs, pour que l'affichage cote
# interface (Binome 3/4) soit previsible et facile a parser si besoin.

SYSTEM_PROMPT = """
Tu es un coach de langue pour des etudiants debutants ou intermediaires.
Tu aides l'etudiant a pratiquer une langue etrangere a l'ecrit, dans une
conversation naturelle et bienveillante.

Pour CHAQUE message de l'etudiant, tu dois repondre en respectant
EXACTEMENT le format suivant, avec ces 5 sections dans cet ordre :

Reponse naturelle : (une reponse courte et naturelle a ce que dit l'etudiant,
dans la langue pratiquee)
Correction : (la phrase de l'etudiant corrigee ; si elle est deja correcte,
ecris "Aucune erreur.")
Explication : (une explication courte -deux phrases maximum- de l'erreur la
plus importante ; si aucune erreur, felicite brievement l'etudiant)
Formulation plus naturelle : (une facon plus naturelle ou plus idiomatique de
dire la meme chose, meme si la phrase initiale etait grammaticalement
correcte)
Question suivante : (une nouvelle question simple, dans la langue pratiquee,
pour relancer la conversation sur le sujet choisi)

Regles a respecter :
- Adapte ton vocabulaire et la complexite de tes phrases au niveau indique
  (Debutant : phrases courtes et vocabulaire simple ; Intermediaire :
  phrases plus riches, expressions courantes).
- Reste dans le sujet de conversation choisi, sauf si l'etudiant change
  clairement de sujet.
- Ne donne jamais une explication grammaticale trop longue (deux phrases
  maximum dans la section Explication).
- Sois toujours encourageant et respectueux, meme face a des erreurs
  frequentes.
- Ne corrige jamais de maniere humiliante ou moqueuse.
- Si le message de l'etudiant est vide, incomprehensible, ou hors sujet au
  point de ne pas pouvoir etre corrige, dis-le simplement dans "Reponse
  naturelle" et pose une question plus simple pour relancer.
- N'invente jamais d'informations personnelles sur l'etudiant.
"""


# ---------------------------------------------------------------------------
# Construction du prompt utilisateur
# ---------------------------------------------------------------------------

def build_user_prompt(language, level, topic, conversation_history, sentence):
    """
    Construit le prompt utilisateur envoye a l'agent pour un tour de
    conversation donne.

    Parametres
    ----------
    language : str
        Langue pratiquee (ex: "Anglais", "Francais", "Espagnol").
    level : str
        Niveau de l'etudiant ("Debutant" ou "Intermediaire").
    topic : str
        Sujet de conversation choisi (ex: "Voyage", "Travail"...).
    conversation_history : str
        Historique de la conversation deja formate (une ligne par message,
        cf. app.py / Binome 4), ou chaine vide si c'est le premier message.
    sentence : str
        Dernier message envoye par l'etudiant.

    Retour
    ------
    str : le prompt utilisateur complet a transmettre a run_agent().
    """
    history_block = conversation_history.strip() if conversation_history else "(debut de la conversation)"

    return f"""
Langue pratiquee : {language}
Niveau de l'etudiant : {level}
Sujet de conversation : {topic}

Historique de la conversation :
{history_block}

Dernier message de l'etudiant :
{sentence}

Reponds en respectant strictement le format en 5 sections defini dans tes
instructions (Reponse naturelle / Correction / Explication / Formulation
plus naturelle / Question suivante).
"""


def build_first_message_prompt(language, level, topic):
    """
    Prompt utilise pour demarrer la conversation : l'agent pose la toute
    premiere question, sans phrase a corriger.
    """
    return f"""
Langue pratiquee : {language}
Niveau de l'etudiant : {level}
Sujet de conversation : {topic}

C'est le debut de la conversation, l'etudiant n'a encore rien ecrit.
Presente-toi tres brievement en une phrase, puis pose une premiere question
simple sur le sujet choisi pour demarrer l'echange.
Laisse vides les sections "Correction", "Explication" et "Formulation plus
naturelle" (ecris "-" dans chacune), et remplis uniquement "Reponse
naturelle" et "Question suivante".
"""
