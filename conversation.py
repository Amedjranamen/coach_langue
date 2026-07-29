# -*- coding: utf-8 -*-
"""
conversation.py
----------------
Binome 4 (G5 - DAR B, Groupe 3) : Historique & logique conversationnelle

Ce module centralise tout ce qui concerne la gestion de la conversation :
- validation du message saisi par l'etudiant ;
- construction de l'historique texte envoye au modele (avec une fenetre
  glissante, pour eviter un prompt trop long si la conversation devient
  tres longue) ;
- petites fonctions utilitaires (compteur de tours, dernier message...).

Reference : sujet du Projet 3 (sections 7.2 et 7.4.2 a 7.4.5).
"""

# ---------------------------------------------------------------------------
# Constantes de configuration
# ---------------------------------------------------------------------------

# Longueur maximale autorisee pour un message etudiant (caracteres).
# Au-dela, le prompt devient difficile a traiter correctement par le modele
# et l'experience utilisateur s'en trouve degradee.
MAX_MESSAGE_LENGTH = 500

# Nombre maximum de *tours* (paires message etudiant / reponse agent)
# conserves dans l'historique envoye au modele. Au-dela, on ne garde que
# les plus recents : cela evite un prompt qui grossit indefiniment (couts,
# lenteur, risque de depasser la fenetre de contexte) sur une conversation
# tres longue, tout en gardant assez de contexte pour rester coherent.
MAX_HISTORY_TURNS = 8


# ---------------------------------------------------------------------------
# Validation des messages
# ---------------------------------------------------------------------------

def validate_user_message(sentence, last_user_message=None):
    """
    Valide le message saisi par l'etudiant avant de l'envoyer a l'agent.

    Parametres
    ----------
    sentence : str
        Le message tel que saisi par l'etudiant.
    last_user_message : str | None
        Le precedent message envoye par l'etudiant (pour detecter un envoi
        en double, par exemple un double-clic accidentel).

    Retour
    ------
    tuple (is_valid: bool, error_message: str | None)
    """
    if sentence is None or not sentence.strip():
        return False, "Veuillez ecrire un message avant d'envoyer."

    cleaned = sentence.strip()

    if len(cleaned) > MAX_MESSAGE_LENGTH:
        return False, (
            f"Votre message est trop long ({len(cleaned)} caracteres). "
            f"Limitez-vous a {MAX_MESSAGE_LENGTH} caracteres."
        )

    if last_user_message is not None and cleaned == last_user_message.strip():
        return False, (
            "Vous venez deja d'envoyer ce message. "
            "Ecrivez une nouvelle phrase pour continuer la conversation."
        )

    return True, None


# ---------------------------------------------------------------------------
# Construction de l'historique envoye au modele
# ---------------------------------------------------------------------------

def build_conversation_history_text(messages, max_turns=MAX_HISTORY_TURNS):
    """
    Construit l'historique texte (une ligne par message, "role: contenu")
    a partir de la liste des messages en session, en ne gardant que les
    `max_turns` derniers tours pour eviter un prompt trop long.

    Parametres
    ----------
    messages : list[dict]
        Liste de messages {"role": "user"|"assistant", "content": str, ...}.
    max_turns : int
        Nombre maximum de tours (paires message/reponse) a conserver.

    Retour
    ------
    str : l'historique formate, ou chaine vide si `messages` est vide.
    """
    if not messages:
        return ""

    max_messages = max_turns * 2
    recent_messages = messages[-max_messages:] if len(messages) > max_messages else messages

    lines = [f"{m['role']}: {m['content']}" for m in recent_messages]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Utilitaires
# ---------------------------------------------------------------------------

def count_exchanges(messages):
    """Nombre de tours de l'etudiant (messages avec role == 'user')."""
    return sum(1 for m in messages if m.get("role") == "user")


def get_last_user_message(messages):
    """Renvoie le contenu du dernier message envoye par l'etudiant, ou
    None s'il n'y en a pas encore."""
    for message in reversed(messages):
        if message.get("role") == "user":
            return message.get("content")
    return None


def is_history_truncated(messages, max_turns=MAX_HISTORY_TURNS):
    """Indique si l'historique envoye au modele a ete tronque (utile pour
    informer l'utilisateur, par exemple via un petit badge dans l'interface)."""
    return count_exchanges(messages) > max_turns
