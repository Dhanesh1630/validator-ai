"""UI rendering helpers for the Streamlit app."""

import html
from typing import Dict, List, Optional, Tuple

import streamlit as st

Message = Dict[str, str]


def apply_custom_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        :root {
            --primary: #4f46e5;
            --primary-hover: #4338ca;
            --bg-main: #ffffff;
            --bg-secondary: #f8fafc;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --border-color: #e2e8f0;
            --chat-bg: #ffffff;
            --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
            --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        }

        @media (prefers-color-scheme: dark) {
            :root {
                --bg-main: #0f172a;
                --bg-secondary: #020617;
                --text-main: #f8fafc;
                --text-muted: #94a3b8;
                --border-color: #1e293b;
                --chat-bg: #0f172a;
            }
        }

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        }

        [data-testid="stAppViewContainer"] {
            background-color: var(--bg-secondary) !important;
            background-image: radial-gradient(circle at 50% 0%, rgba(79, 70, 229, 0.05) 0%, transparent 60%);
        }

        .hero-container {
            text-align: center;
            padding: 4rem 1rem 3rem 1rem;
            animation: fadeIn 0.8s ease-out;
        }

        .hero-badge {
            display: inline-block;
            background: rgba(79, 70, 229, 0.1);
            color: #4f46e5;
            padding: 0.35rem 1rem;
            border-radius: 9999px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-bottom: 1.5rem;
            border: 1px solid rgba(79, 70, 229, 0.2);
        }

        .hero-title {
            font-size: 3.2rem;
            font-weight: 700;
            color: var(--text-main);
            margin-bottom: 1rem;
            letter-spacing: -0.02em;
            line-height: 1.2;
        }

        .hero-title span {
            background: linear-gradient(135deg, #4f46e5 0%, #06b6d4 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .hero-subtitle {
            font-size: 1.15rem;
            color: var(--text-muted);
            max-width: 650px;
            margin: 0 auto;
            line-height: 1.6;
        }

        [data-testid="stChatMessage"] {
            background-color: var(--chat-bg) !important;
            border: 1px solid var(--border-color) !important;
            border-radius: 16px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1rem;
            box-shadow: var(--shadow-sm);
            animation: slideUp 0.4s ease-out;
            color: var(--text-main) !important;
        }

        [data-testid="stChatMessage"] p,
        [data-testid="stChatMessage"] li {
            color: var(--text-main) !important;
        }

        .user-message-body {
            background: linear-gradient(135deg, #4f46e5 0%, #3730a3 100%);
            color: #ffffff !important;
            padding: 1.1rem 1.5rem;
            border-radius: 18px;
            border-bottom-right-radius: 4px;
            display: inline-block;
            box-shadow: var(--shadow-md);
            font-size: 1rem;
            line-height: 1.6;
            margin: 0;
        }

        .user-message-body p {
            color: #ffffff !important;
            margin: 0;
        }

        [data-testid="stSidebar"] {
            border-right: 1px solid var(--border-color);
        }

        [data-testid="stSidebar"] button[kind="primary"] {
            border-radius: 10px;
            font-weight: 600;
            background-color: var(--primary);
            color: white;
            border: none;
            transition: all 0.2s ease;
            padding: 0.6rem;
        }

        [data-testid="stSidebar"] button[kind="primary"]:hover {
            background-color: var(--primary-hover);
            transform: translateY(-2px);
        }

        [data-testid="stSidebar"] button[kind="secondary"] {
            border-radius: 8px;
            border: none;
            background-color: transparent;
            color: var(--text-muted);
            justify-content: flex-start;
            text-align: left;
            padding: 0.5rem 0.75rem;
            font-weight: 500;
            transition: all 0.2s ease;
            width: 100%;
        }

        [data-testid="stSidebar"] button[kind="secondary"]:hover {
            background-color: rgba(79, 70, 229, 0.08);
            color: var(--primary);
        }

        [data-testid="stChatInput"] {
            padding-bottom: 2rem;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes slideUp {
            from { opacity: 0; transform: translateY(15px); }
            to { opacity: 1; transform: translateY(0); }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _session_title(messages: List[Message]) -> str:
    for message in messages:
        if message.get("role") == "user":
            words = message.get("content", "").split()
            if not words:
                continue
            title = " ".join(words[:4])
            if len(words) > 4:
                title += "..."
            return title
    return "New Idea"


def render_sidebar(
    chat_sessions: Dict[str, List[Message]],
    current_session_id: str,
) -> Tuple[bool, Optional[str]]:
    create_new = False
    selected_session_id: Optional[str] = None

    with st.sidebar:
        st.markdown(
            "<h2 style='text-align: center; margin-bottom: 2rem;'>🚀 Validator.AI</h2>",
            unsafe_allow_html=True,
        )

        if st.button("➕ New Chat", use_container_width=True, type="primary"):
            create_new = True

        st.divider()
        st.markdown("### 🕒 Recent Ideas")

        for session_id in reversed(list(chat_sessions.keys())):
            title = _session_title(chat_sessions[session_id])
            is_active = session_id == current_session_id
            label = f"👉 {title}" if is_active else f"💬 {title}"

            if st.button(
                label,
                key=f"btn_{session_id}",
                use_container_width=True,
                type="secondary",
            ):
                selected_session_id = session_id

        st.divider()
        st.markdown("### 💡 Tips for success")
        st.success("1. Be concise.\n2. State the exact problem.\n3. Mention your target audience.")

    return create_new, selected_session_id


def render_message_content(role: str, content: str) -> None:
    if role == "user":
        safe_content = html.escape(content).replace("\n", "<br>")
        st.markdown(
            f'<div class="user-message-body">{safe_content}</div>',
            unsafe_allow_html=True,
        )
        return

    st.markdown(content)


def render_chat_history(messages: List[Message]) -> None:
    for message in messages:
        avatar = "👤" if message.get("role") == "user" else "✨"
        with st.chat_message(message.get("role", "assistant"), avatar=avatar):
            render_message_content(message.get("role", "assistant"), message.get("content", ""))


def render_hero(show_hero: bool) -> None:
    if show_hero:
        st.markdown(
            """
            <div class="hero-container">
                <div class="hero-badge">v2.0 Beta • Llama 3.2 Powered</div>
                <h1 class="hero-title">Validate your startup idea in <span>seconds.</span></h1>
                <p class="hero-subtitle">Get brutal, actionable feedback from your personal AI Silicon Valley investor before you write a single line of code.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.write("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
