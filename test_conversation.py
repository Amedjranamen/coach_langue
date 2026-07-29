# -*- coding: utf-8 -*-
"""
test_conversation.py
---------------------
Binome 4 (G5 - DAR B, Groupe 3) : tests de la logique de conversation.

Ce script ne fait AUCUN appel API : il teste uniquement les fonctions pures
de conversation.py (validation, historique, compteurs). A lancer avec :
python test_conversation.py
"""

from conversation import (
    validate_user_message,
    build_conversation_history_text,
    count_exchanges,
    get_last_user_message,
    is_history_truncated,
    MAX_MESSAGE_LENGTH,
    MAX_HISTORY_TURNS,
)


def check(label, condition):
    status = "OK " if condition else "ECHEC"
    print(f"[{status}] {label}")
    return condition


def test_validate_user_message():
    print("\n--- validate_user_message ---")

    valid, error = validate_user_message("Hello, how are you?")
    check("Message normal accepte", valid and error is None)

    valid, error = validate_user_message("")
    check("Message vide refuse", not valid and error)

    valid, error = validate_user_message("   ")
    check("Message uniquement des espaces refuse", not valid and error)

    valid, error = validate_user_message("a" * (MAX_MESSAGE_LENGTH + 1))
    check("Message trop long refuse", not valid and error)

    valid, error = validate_user_message("a" * MAX_MESSAGE_LENGTH)
    check("Message a la limite exacte accepte", valid)

    valid, error = validate_user_message("Same message", last_user_message="Same message")
    check("Message identique au precedent refuse (doublon)", not valid and error)

    valid, error = validate_user_message("New message", last_user_message="Old message")
    check("Message different du precedent accepte", valid)


def test_build_conversation_history_text():
    print("\n--- build_conversation_history_text ---")

    check("Historique vide -> chaine vide", build_conversation_history_text([]) == "")

    messages = [
        {"role": "assistant", "content": "Bonjour !"},
        {"role": "user", "content": "Salut."},
    ]
    history = build_conversation_history_text(messages)
    check(
        "Historique court garde tous les messages",
        "assistant: Bonjour !" in history and "user: Salut." in history,
    )

    # Simule une tres longue conversation (20 tours = 40 messages)
    long_messages = []
    for i in range(20):
        long_messages.append({"role": "assistant", "content": f"Question {i}"})
        long_messages.append({"role": "user", "content": f"Reponse {i}"})

    history = build_conversation_history_text(long_messages, max_turns=MAX_HISTORY_TURNS)
    nb_lines = len(history.strip().split("\n"))
    check(
        f"Historique tronque a {MAX_HISTORY_TURNS * 2} messages max (obtenu: {nb_lines})",
        nb_lines == MAX_HISTORY_TURNS * 2,
    )
    check(
        "Le contenu tronque garde les DERNIERS messages (pas les premiers)",
        "Question 19" in history and "Question 0" not in history,
    )


def test_count_exchanges():
    print("\n--- count_exchanges ---")

    check("Aucun message -> 0 tour", count_exchanges([]) == 0)

    messages = [
        {"role": "assistant", "content": "..."},
        {"role": "user", "content": "..."},
        {"role": "assistant", "content": "..."},
        {"role": "user", "content": "..."},
    ]
    check("2 messages utilisateur -> 2 tours", count_exchanges(messages) == 2)


def test_get_last_user_message():
    print("\n--- get_last_user_message ---")

    check("Aucun message -> None", get_last_user_message([]) is None)

    messages = [
        {"role": "assistant", "content": "Bonjour"},
        {"role": "user", "content": "Premier message"},
        {"role": "assistant", "content": "Reponse"},
        {"role": "user", "content": "Dernier message"},
    ]
    check(
        "Renvoie bien le DERNIER message utilisateur",
        get_last_user_message(messages) == "Dernier message",
    )


def test_is_history_truncated():
    print("\n--- is_history_truncated ---")

    short_messages = [{"role": "user", "content": "x"}] * 3
    check("Conversation courte -> non tronquee", not is_history_truncated(short_messages))

    long_messages = [{"role": "user", "content": "x"}] * (MAX_HISTORY_TURNS + 1)
    check("Conversation longue -> tronquee", is_history_truncated(long_messages))


if __name__ == "__main__":
    test_validate_user_message()
    test_build_conversation_history_text()
    test_count_exchanges()
    test_get_last_user_message()
    test_is_history_truncated()
    print("\nTests termines.")
