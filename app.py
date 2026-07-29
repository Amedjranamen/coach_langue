# -*- coding: utf-8 -*-
"""
app.py
------
Binome 3 (G5 - DAR B, Groupe 3) : Interface Streamlit

Interface de l'Agent IA coach de langue, reproduisant la maquette Stitch
"Lumina Language" (design system fourni par le groupe : cf. DESIGN.md).

Reference : sujet du Projet 3 (section 7.4) + Projet 0 fourni par l'enseignant.
"""

import re
from datetime import datetime

import streamlit as st

from agent import run_agent
from prompts import SYSTEM_PROMPT, build_user_prompt, build_first_message_prompt
from conversation import (
    validate_user_message,
    build_conversation_history_text,
    count_exchanges,
    get_last_user_message,
    is_history_truncated,
    MAX_MESSAGE_LENGTH,
)


# ---------------------------------------------------------------------------
# Configuration de la page
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Coach de langue",
    page_icon="✨",
    layout="centered",
)

LANGUAGES = ["Anglais", "Francais", "Espagnol"]
LANGUAGE_DISPLAY = {
    "Anglais": "🇬🇧 Anglais",
    "Francais": "🇫🇷 Francais",
    "Espagnol": "🇪🇸 Espagnol",
}
LEVELS = ["Debutant", "Intermediaire"]
TOPICS = ["Presentation", "Etudes", "Voyage", "Travail", "Loisirs"]
TOPIC_ICONS = {
    "Presentation": "🎤",
    "Etudes": "🎓",
    "Voyage": "✈️",
    "Travail": "💼",
    "Loisirs": "🎮",
}
TOPIC_GRADIENTS = {
    "Presentation": "linear-gradient(135deg, #0058bd 0%, #734ba1 100%)",
    "Etudes": "linear-gradient(135deg, #2771df 0%, #9f3945 100%)",
    "Voyage": "linear-gradient(135deg, #0058bd 0%, #4aa3ff 60%, #cca0fe 100%)",
    "Travail": "linear-gradient(135deg, #424753 0%, #734ba1 100%)",
    "Loisirs": "linear-gradient(135deg, #9f3945 0%, #f2a93b 100%)",
}


# ---------------------------------------------------------------------------
# Style "Lumina Language" (design system Stitch du groupe)
# ---------------------------------------------------------------------------
LUMINA_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {
    --surface: #f7f9ff;
    --surface-container-lowest: #ffffff;
    --surface-container-low: #f1f4fa;
    --surface-container: #ebeef4;
    --surface-container-high: #e5e8ee;
    --on-surface: #181c20;
    --on-surface-variant: #424753;
    --outline: #727785;
    --outline-variant: #c2c6d5;
    --primary: #0058bd;
    --primary-container: #2771df;
    --secondary: #734ba1;
    --secondary-container: #cca0fe;
    --tertiary: #9f3945;
}

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, sans-serif;
}

.stApp {
    background: var(--surface);
}

.block-container {
    max-width: 800px;
    padding-top: 1rem;
}

/* ---------- En-tete degrade ---------- */
.lumina-header {
    position: sticky;
    top: 0;
    z-index: 999;
    background: rgba(247, 249, 255, 0.85);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    padding: 14px 4px;
    margin: -1rem -1rem 0.5rem -1rem;
    border-bottom: 1px solid var(--outline-variant);
}
.lumina-header-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    max-width: 800px;
    margin: 0 auto;
    padding: 0 12px;
}
.lumina-header-left {
    display: flex;
    align-items: center;
    gap: 6px;
}
.lumina-header-back {
    color: var(--primary);
    font-size: 20px;
    font-weight: 700;
    line-height: 1;
    opacity: 0.85;
}
.lumina-header-account {
    color: var(--on-surface-variant);
    font-size: 20px;
    opacity: 0.85;
}
.lumina-title {
    font-size: 24px;
    font-weight: 700;
    background: linear-gradient(90deg, var(--primary) 0%, var(--secondary) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* ---------- Carte d'illustration (etat d'accueil) ---------- */
.hero-illustration {
    width: 100%;
    max-width: 400px;
    margin: 14px auto 0 auto;
    aspect-ratio: 16 / 9;
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 56px;
    box-shadow: 0px 8px 24px rgba(0, 88, 189, 0.12);
    border: 1px solid rgba(194, 198, 213, 0.3);
}

/* ---------- Avatar assistant ---------- */
.avatar {
    width: 32px;
    height: 32px;
    min-width: 32px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    margin-right: 8px;
    box-shadow: 0px 2px 8px rgba(0, 88, 189, 0.25);
}

/* ---------- Nav decorative basse ---------- */
.lumina-bottomnav {
    display: flex;
    justify-content: center;
    gap: 28px;
    padding: 6px 0 2px 0;
    margin-top: 6px;
    opacity: 0.85;
}
.lumina-bottomnav span {
    font-size: 18px;
}
.lumina-bottomnav .active {
    background: var(--secondary-container);
    padding: 6px 12px;
    border-radius: 999px;
}

/* ---------- Hero ---------- */
.lumina-hero {
    text-align: center;
    padding: 8px 8px 4px 8px;
}
.lumina-hero h2 {
    font-size: 22px;
    font-weight: 600;
    color: var(--on-surface);
    margin: 4px 0 6px 0;
}
.lumina-hero p {
    font-size: 15px;
    color: var(--on-surface-variant);
    margin: 0 0 10px 0;
}
.pill-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 8px;
    margin-bottom: 6px;
}
.pill {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 6px 14px;
    border-radius: 999px;
    background: var(--surface-container-high);
    border: 1px solid var(--outline-variant);
    color: var(--on-surface);
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.02em;
}

/* ---------- Bulles de chat ---------- */
.msg-row { display: flex; margin: 14px 0; align-items: flex-start; }
.msg-row.user { justify-content: flex-end; }
.msg-row.assistant { justify-content: flex-start; }

.bubble {
    max-width: 82%;
    padding: 14px 18px;
    font-size: 15.5px;
    line-height: 1.5;
}
.bubble-user {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    color: #ffffff;
    border-radius: 22px 22px 4px 22px;
    box-shadow: 0px 4px 16px rgba(0, 88, 189, 0.18);
}
.bubble-assistant {
    background: var(--surface-container-low);
    color: var(--on-surface);
    border: 1px solid rgba(194, 198, 213, 0.4);
    border-radius: 22px 22px 22px 4px;
    box-shadow: 0px 4px 20px rgba(0, 0, 0, 0.04);
}
.msg-time {
    font-size: 10px;
    color: var(--outline);
    margin-top: 4px;
    text-align: right;
}
.msg-row.assistant .msg-time { text-align: left; }

.natural-reply { margin: 0 0 10px 0; }

.feedback-card {
    background: rgba(229, 232, 238, 0.5);
    border-left: 4px solid var(--primary);
    border-radius: 12px;
    padding: 12px 14px;
    margin-bottom: 10px;
}
.feedback-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--primary);
    margin-bottom: 3px;
}
.feedback-correction {
    font-size: 15px;
    font-weight: 500;
    color: var(--on-surface);
    margin-bottom: 8px;
}
.feedback-explanation {
    font-size: 13.5px;
    color: var(--on-surface-variant);
    line-height: 1.5;
}

.native-tip {
    background: rgba(204, 160, 254, 0.15);
    border-radius: 10px;
    padding: 10px 14px;
    margin-bottom: 10px;
    display: flex;
    gap: 10px;
    align-items: flex-start;
}
.native-tip-icon { font-size: 16px; margin-top: 1px; }
.native-tip-label {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.05em;
    color: var(--secondary);
    text-transform: uppercase;
    margin-bottom: 2px;
}
.native-tip-text {
    font-size: 13.5px;
    font-style: italic;
    color: var(--on-surface-variant);
}

.next-question {
    font-size: 15.5px;
    font-weight: 500;
    color: var(--on-surface);
    border-top: 1px solid rgba(194, 198, 213, 0.4);
    padding-top: 8px;
    margin-top: 2px;
}

/* ---------- Sidebar (panneau reglages) ---------- */
section[data-testid="stSidebar"] {
    background: var(--surface);
    border-right: 1px solid var(--outline-variant);
}
.sidebar-title {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 20px;
    font-weight: 600;
    color: var(--on-surface);
    margin-bottom: 4px;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface-container-low);
    border-radius: 12px !important;
    box-shadow: 0px 4px 20px rgba(0, 0, 0, 0.04);
    border: none !important;
}
.settings-label {
    font-size: 13px;
    font-weight: 600;
    color: var(--on-surface);
    margin-bottom: 6px;
}

/* Boutons (par defaut : segmented control "Niveau", pilule pleine) */
.stButton > button {
    border-radius: 999px;
    font-weight: 600;
    font-size: 13px;
    transition: all 0.15s ease-in-out;
}
.stButton > button[kind="secondary"] {
    background: var(--surface-container-lowest);
    border: 1px solid var(--outline-variant);
    color: var(--on-surface-variant);
}
.stButton > button[kind="primary"] {
    background: var(--primary);
    border: 1px solid var(--primary);
    color: #ffffff;
}
.stButton > button[kind="secondary"]:hover {
    border-color: var(--primary);
    color: var(--primary);
}

/* Cartes "Sujet de conversation" (boutons 3 a 7 dans la sidebar) :
   carte outline, pas de remplissage plein comme le niveau */
section[data-testid="stSidebar"] div[data-testid="stButton"]:nth-of-type(n+3):nth-of-type(-n+7) button {
    border-radius: 14px !important;
    height: 64px;
    font-weight: 500 !important;
}
section[data-testid="stSidebar"] div[data-testid="stButton"]:nth-of-type(n+3):nth-of-type(-n+7) button[kind="secondary"] {
    background: var(--surface-container-lowest) !important;
    border: 1px solid var(--outline-variant) !important;
    color: var(--on-surface) !important;
}
section[data-testid="stSidebar"] div[data-testid="stButton"]:nth-of-type(n+3):nth-of-type(-n+7) button[kind="primary"] {
    background: rgba(0, 88, 189, 0.06) !important;
    border: 2px solid var(--primary) !important;
    color: var(--on-surface) !important;
}

/* Bouton "Nouvelle conversation" : degrade plein, comme la maquette */
section[data-testid="stSidebar"] div[data-testid="stButton"]:nth-last-of-type(1) button {
    background: linear-gradient(90deg, var(--primary) 0%, var(--secondary) 100%) !important;
    border: none !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    height: 46px;
}

/* Champ de saisie du chat */
[data-testid="stChatInput"] {
    border-radius: 999px !important;
}
[data-testid="stChatInput"]:focus-within {
    box-shadow: 0 0 0 3px rgba(0, 88, 189, 0.12) !important;
}

footer, #MainMenu { visibility: hidden; }
</style>
"""

st.markdown(LUMINA_CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Parsing de la reponse structuree de l'agent (5 sections)
# ---------------------------------------------------------------------------
SECTION_PATTERNS = [
    ("natural", r"r[ée]ponse naturelle\s*:?"),
    ("correction", r"correction\s*:?"),
    ("explanation", r"explication\s*:?"),
    ("native_style", r"formulation plus naturelle\s*:?"),
    ("next_question", r"question suivante\s*:?"),
]


def parse_agent_response(text):
    """Decoupe la reponse de l'agent en 5 sections, tolerant aux accents
    manquants et a la casse. Si le format n'est pas reconnu, tout le texte
    est place dans "natural" (repli gracieux)."""
    combined = "|".join(f"(?P<{name}>{pattern})" for name, pattern in SECTION_PATTERNS)
    matches = list(re.finditer(combined, text, flags=re.IGNORECASE))

    sections = {name: "" for name, _ in SECTION_PATTERNS}

    if not matches:
        sections["natural"] = text.strip()
        return sections

    for i, m in enumerate(matches):
        name = m.lastgroup
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        sections[name] = text[start:end].strip(" \n:-")

    return sections


def is_empty_section(value):
    return not value or value.strip() in ("-", "")


# ---------------------------------------------------------------------------
# Sidebar : panneau de reglages (ecran "Settings" de la maquette)
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="sidebar-title">⚙️ Reglages</div>', unsafe_allow_html=True)
    st.write("")

    with st.container(border=True):
        st.markdown('<div class="settings-label">🌐 Langue a pratiquer</div>', unsafe_allow_html=True)
        language = st.selectbox(
            "Langue a pratiquer",
            LANGUAGES,
            format_func=lambda x: LANGUAGE_DISPLAY[x],
            label_visibility="collapsed",
            key="language",
        )

    st.write("")

    with st.container(border=True):
        st.markdown('<div class="settings-label">🎯 Niveau</div>', unsafe_allow_html=True)
        if "level" not in st.session_state:
            st.session_state.level = "Debutant"
        cols = st.columns(2)
        for col, lvl in zip(cols, LEVELS):
            with col:
                if st.button(
                    lvl,
                    key=f"level_{lvl}",
                    use_container_width=True,
                    type="primary" if st.session_state.level == lvl else "secondary",
                ):
                    st.session_state.level = lvl
                    st.rerun()
        level = st.session_state.level

    st.write("")

    with st.container(border=True):
        st.markdown('<div class="settings-label">💬 Sujet de conversation</div>', unsafe_allow_html=True)
        if "topic" not in st.session_state:
            st.session_state.topic = "Voyage"
        cols = st.columns(2)
        for i, tpc in enumerate(TOPICS):
            with cols[i % 2]:
                label = f"{TOPIC_ICONS[tpc]} {tpc}"
                if st.button(
                    label,
                    key=f"topic_{tpc}",
                    use_container_width=True,
                    type="primary" if st.session_state.topic == tpc else "secondary",
                ):
                    st.session_state.topic = tpc
                    st.rerun()
        topic = st.session_state.topic

    st.write("")

    if st.button("🔄 Nouvelle conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.settings_snapshot = None
        st.rerun()

    st.markdown("---")
    st.caption("Agent IA coach de langue — G5 (DAR B, Groupe 3) — API Gemini")


# ---------------------------------------------------------------------------
# En-tete + Hero (ecran "Welcome" / "Chat" de la maquette)
# ---------------------------------------------------------------------------
st.markdown(
    '<div class="lumina-header"><div class="lumina-header-inner">'
    '<div class="lumina-header-left">'
    '<span class="lumina-header-back">‹</span>'
    '<span class="lumina-title">✨ Coach de langue</span>'
    '</div>'
    '<span class="lumina-header-account">👤</span>'
    '</div></div>',
    unsafe_allow_html=True,
)

exchange_count = count_exchanges(st.session_state.get("messages", []))
turn_pill = f'<span class="pill">🗨️ Tour {exchange_count}</span>' if exchange_count > 0 else ""

st.markdown(
    f"""
    <div class="lumina-hero">
        <h2>Bonjour !</h2>
        <p>Pratiquez une langue etrangere, obtenez des corrections et progressez a votre rythme.</p>
        <div class="pill-row">
            <span class="pill">{LANGUAGE_DISPLAY[language]}</span>
            <span class="pill">🎯 {level}</span>
            <span class="pill">{TOPIC_ICONS[topic]} {topic}</span>
            {turn_pill}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Etat de session
# ---------------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "settings_snapshot" not in st.session_state:
    st.session_state.settings_snapshot = None

current_settings = (language, level, topic)

if (
    st.session_state.settings_snapshot is not None
    and st.session_state.settings_snapshot != current_settings
    and st.session_state.messages
):
    st.info(
        "Les reglages ont change : une nouvelle conversation demarre "
        "avec la nouvelle langue/niveau/sujet."
    )
    st.session_state.messages = []

st.session_state.settings_snapshot = current_settings


# ---------------------------------------------------------------------------
# Premier message automatique
# ---------------------------------------------------------------------------
if not st.session_state.messages:
    with st.spinner("L'agent prepare la conversation..."):
        try:
            first_prompt = build_first_message_prompt(language, level, topic)
            first_answer = run_agent(SYSTEM_PROMPT, first_prompt)
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": first_answer,
                    "time": datetime.now().strftime("%H:%M"),
                }
            )
        except Exception as error:
            st.error(f"Erreur lors de l'appel a l'API : {error}")


# ---------------------------------------------------------------------------
# Rendu d'un message assistant sous forme de carte structuree
# ---------------------------------------------------------------------------
def render_assistant_bubble(content, time_str):
    sections = parse_agent_response(content)

    html = ['<div class="msg-row assistant"><div class="avatar"></div><div class="bubble bubble-assistant">']

    if not is_empty_section(sections["natural"]):
        html.append(f'<p class="natural-reply">{sections["natural"]}</p>')

    has_correction = not is_empty_section(sections["correction"])
    has_explanation = not is_empty_section(sections["explanation"])
    no_error = has_correction and sections["correction"].strip().lower().startswith("aucune erreur")

    if has_correction or has_explanation:
        html.append('<div class="feedback-card">')
        if no_error:
            html.append('<div class="feedback-label">✅ Aucune erreur</div>')
        elif has_correction:
            html.append('<div class="feedback-label">✏️ Version corrigee</div>')
            html.append(f'<div class="feedback-correction">{sections["correction"]}</div>')
        if has_explanation:
            html.append(f'<div class="feedback-explanation">{sections["explanation"]}</div>')
        html.append('</div>')

    if not is_empty_section(sections["native_style"]):
        html.append(
            '<div class="native-tip">'
            '<span class="native-tip-icon">✨</span>'
            '<div>'
            '<div class="native-tip-label">Style naturel</div>'
            f'<div class="native-tip-text">{sections["native_style"]}</div>'
            '</div></div>'
        )

    if not is_empty_section(sections["next_question"]):
        html.append(f'<p class="next-question">{sections["next_question"]}</p>')

    html.append(f'<div class="msg-time">{time_str}</div>')
    html.append('</div></div>')

    st.markdown("".join(html), unsafe_allow_html=True)


def render_user_bubble(content, time_str):
    st.markdown(
        f'<div class="msg-row user"><div class="bubble bubble-user">'
        f'{content}<div class="msg-time">{time_str}</div>'
        f'</div></div>',
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Affichage de l'historique
# ---------------------------------------------------------------------------
for message in st.session_state.messages:
    time_str = message.get("time", "")
    if message["role"] == "user":
        render_user_bubble(message["content"], time_str)
    else:
        render_assistant_bubble(message["content"], time_str)

# Illustration decorative du sujet : uniquement sur l'ecran d'accueil
# (juste le message de bienvenue, avant toute reponse de l'etudiant),
# comme la photo d'illustration de la maquette.
if len(st.session_state.messages) == 1:
    st.markdown(
        f'<div class="hero-illustration" style="background:{TOPIC_GRADIENTS[topic]};">'
        f'{TOPIC_ICONS[topic]}'
        f'</div>',
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Saisie utilisateur
# ---------------------------------------------------------------------------
st.caption(f"✏️ Message limite a {MAX_MESSAGE_LENGTH} caracteres.")
sentence = st.chat_input("Ecrivez votre message ici...")

if sentence:
    last_user_message = get_last_user_message(st.session_state.messages)
    is_valid, error_message = validate_user_message(sentence, last_user_message)

    if not is_valid:
        st.warning(error_message)
        st.stop()

    now_str = datetime.now().strftime("%H:%M")
    st.session_state.messages.append(
        {"role": "user", "content": sentence.strip(), "time": now_str}
    )
    render_user_bubble(sentence.strip(), now_str)

    if is_history_truncated(st.session_state.messages[:-1]):
        st.caption(
            "ℹ️ La conversation est longue : seuls les derniers echanges "
            "sont transmis a l'agent pour garder des reponses rapides et pertinentes."
        )

    conversation_history = build_conversation_history_text(st.session_state.messages[:-1])

    user_prompt = build_user_prompt(
        language=language,
        level=level,
        topic=topic,
        conversation_history=conversation_history,
        sentence=sentence.strip(),
    )

    with st.spinner("L'agent reflechit..."):
        try:
            answer = run_agent(SYSTEM_PROMPT, user_prompt)
            answer_time = datetime.now().strftime("%H:%M")
            st.session_state.messages.append(
                {"role": "assistant", "content": answer, "time": answer_time}
            )
            render_assistant_bubble(answer, answer_time)
        except Exception as error:
            st.error(f"Erreur lors de l'appel a l'API : {error}")
