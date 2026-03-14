import html

import streamlit as st
from agent import evaluate_idea, stream_idea_evaluation

st.set_page_config(page_title="AI Idea Validator", page_icon="💼", layout="wide")

WELCOME_MESSAGE = """Hey there! I'm your AI investor 💼.

Pitch your startup idea in one message, and I will evaluate it across:
1. Market reality
2. Technical feasibility & differentiation
3. One high-impact improvement suggestion
"""


def apply_custom_styles() -> None:
    st.markdown(
        """
        <style>
        :root {
            --page-bg: #f4efe6;
            --page-bg-soft: #fbf8f2;
            --panel-bg: rgba(255, 252, 247, 0.88);
            --card-bg: #fffdfa;
            --sidebar-bg: #1f1a17;
            --sidebar-panel: #2b241f;
            --border: #d8cbb8;
            --border-strong: #b79f7d;
            --text-main: #1f2933;
            --text-soft: #5b6670;
            --accent: #8b5e3c;
            --accent-soft: #eadfce;
            --user-bubble: #2f261f;
            --user-text: #f8f2ea;
            --shadow: 0 18px 40px rgba(64, 45, 24, 0.08);
        }

        @keyframes fadeSlideUp {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(circle at top, rgba(183, 159, 125, 0.18), transparent 32%),
                linear-gradient(180deg, var(--page-bg-soft) 0%, var(--page-bg) 100%);
        }

        .main .block-container {
            max-width: 920px;
            padding-top: 1.4rem;
            padding-bottom: 1.8rem;
        }

        [data-testid="stSidebar"] {
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.03), rgba(255, 255, 255, 0)),
                var(--sidebar-bg);
            border-right: 1px solid rgba(255, 255, 255, 0.06);
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] div {
            color: #ececf1;
        }

        [data-testid="stSidebar"] .stButton > button {
            background-color: var(--sidebar-panel);
            color: #ffffff;
            border: 1px solid rgba(255, 255, 255, 0.16);
            border-radius: 12px;
            font-weight: 600;
            transition: all 0.2s ease;
        }

        [data-testid="stSidebar"] .stButton > button:hover {
            border-color: #f0d6ae;
            color: #f8e8cb;
            transform: translateY(-1px);
        }

        [data-testid="stChatMessage"] {
            border: 1px solid var(--border);
            border-radius: 18px;
            background: linear-gradient(180deg, #fffdfa 0%, #fbf7f0 100%);
            padding: 0.35rem 0.75rem;
            box-shadow: var(--shadow);
            animation: fadeSlideUp 0.32s ease-out both;
        }

        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] span,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] strong,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h1,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h2,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h3 {
            color: var(--text-main) !important;
        }

        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p {
            line-height: 1.6;
        }

        .main .block-container h1,
        .main .block-container h2,
        .main .block-container h3 {
            color: #2a2118;
            letter-spacing: -0.02em;
            font-family: Georgia, "Times New Roman", serif;
        }

        .main .block-container p,
        .main .block-container li,
        .main .block-container label,
        .main .block-container span,
        .main .block-container div:not([data-testid="stSidebar"] div) {
            color: var(--text-main);
        }

        [data-testid="stCaptionContainer"] {
            color: var(--text-soft);
        }

        [data-testid="stChatInput"] {
            background: transparent;
        }

        [data-testid="stChatInput"] > div,
        [data-testid="stChatInput"] form,
        [data-testid="stChatInput"] section {
            background: var(--card-bg) !important;
            border: 1px solid var(--border) !important;
            border-radius: 18px !important;
            box-shadow: var(--shadow) !important;
        }

        [data-testid="stChatInput"] textarea,
        [data-testid="stChatInput"] input,
        [data-testid="stChatInput"] div[contenteditable="true"] {
            color: var(--text-main) !important;
            -webkit-text-fill-color: var(--text-main) !important;
            background: var(--card-bg) !important;
            caret-color: var(--accent);
        }

        [data-testid="stChatInput"] textarea::placeholder,
        [data-testid="stChatInput"] input::placeholder,
        [data-testid="stChatInput"] div[contenteditable="true"]::before {
            color: #8d7f73 !important;
        }

        [data-testid="stChatInput"] button {
            background: var(--accent-soft);
            color: #4f3422;
            border-radius: 12px;
            border: 1px solid var(--border);
            transition: transform 0.2s ease, background 0.2s ease;
        }

        [data-testid="stChatInput"] button:hover {
            background: #e1d0b7;
            transform: translateY(-1px);
        }

        .hero-card {
            background: linear-gradient(135deg, rgba(255, 253, 250, 0.94), rgba(248, 241, 228, 0.92));
            border: 1px solid var(--border);
            border-radius: 24px;
            padding: 1.2rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow: var(--shadow);
            animation: fadeSlideUp 0.45s ease-out both;
        }

        .hero-card,
        .hero-card div,
        .hero-card p,
        .hero-card h1,
        .hero-card h2,
        .hero-card h3,
        .hero-card span {
            color: var(--text-main) !important;
        }

        .hero-eyebrow {
            color: var(--accent) !important;
            font-size: 0.82rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            margin-bottom: 0.35rem;
        }

        .hero-title {
            color: #2a2118 !important;
            font-family: Georgia, "Times New Roman", serif;
            font-size: 2rem;
            line-height: 1.15;
            margin: 0;
        }

        .hero-copy {
            color: var(--text-soft) !important;
            margin-top: 0.55rem;
            margin-bottom: 0;
            font-size: 1rem;
        }

        .user-message-body {
            background: linear-gradient(180deg, #352b23 0%, #2b221c 100%);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            color: var(--user-text) !important;
            padding: 0.9rem 1rem;
            box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);
        }

        .user-message-body,
        .user-message-body p,
        .user-message-body span,
        .user-message-body strong {
            color: var(--user-text) !important;
            margin: 0;
        }

        [data-testid="stSpinner"] {
            color: var(--accent);
        }

        @media (prefers-reduced-motion: reduce) {
            [data-testid="stChatMessage"],
            .hero-card,
            [data-testid="stSidebar"] .stButton > button,
            [data-testid="stChatInput"] button {
                animation: none !important;
                transition: none !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def init_chat_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": WELCOME_MESSAGE}
        ]


def reset_chat() -> None:
    st.session_state.messages = [
        {"role": "assistant", "content": WELCOME_MESSAGE}
    ]


def render_sidebar() -> None:
    with st.sidebar:
        st.markdown("## 💡 Idea Validator")
        st.markdown("### 📌 About")
        st.write(
            "A classic investor-style chat interface for testing startup ideas with"
            " sharper, easier-to-read feedback."
        )
        st.write("Built with Streamlit + LangChain + Ollama.")

        st.divider()
        if st.button("🧹 Clear conversation", use_container_width=True):
            reset_chat()
            st.rerun()

        st.divider()
        st.markdown("### ✅ Better Prompts")
        st.caption("Include users, pain point, and your unique edge for best results.")


def render_chat_history() -> None:
    for message in st.session_state.messages:
        avatar = "🧑‍💻" if message["role"] == "user" else "💼"
        with st.chat_message(message["role"], avatar=avatar):
            render_message_content(message["role"], message["content"])


def render_message_content(role: str, content: str) -> None:
    if role == "user":
        safe_content = html.escape(content).replace("\n", "<br>")
        st.markdown(
            f'<div class="user-message-body">{safe_content}</div>',
            unsafe_allow_html=True,
        )
        return

    st.markdown(content)


def handle_user_prompt(prompt: str) -> None:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user", avatar="🧑‍💻"):
        render_message_content("user", prompt)

    with st.chat_message("assistant", avatar="💼"):
        try:
            with st.spinner("🧠 AI investor is reviewing your pitch..."):
                response = st.write_stream(stream_idea_evaluation(prompt))
        except Exception:
            try:
                with st.spinner("🧠 Falling back to standard response mode..."):
                    response = evaluate_idea(prompt)
                st.markdown(response)
            except Exception:
                response = (
                    "⚠️ I couldn't analyze that right now. "
                    "Please check your local model connection and try again."
                )
                st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})


def main() -> None:
    apply_custom_styles()
    init_chat_state()
    render_sidebar()

    st.markdown(
        """
        <section class="hero-card">
            <div class="hero-eyebrow" style="color: #8b5e3c;">AI Investor Desk</div>
            <h1 class="hero-title" style="color: #2a2118;">Classic startup feedback, clearer on screen.</h1>
            <p class="hero-copy" style="color: #5b6670;">Pitch your idea below and get concise investor-style analysis in a cleaner, warmer chat layout.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.caption("💬 Clear contrast, classic styling, and subtle motion for a smoother chat experience.")

    render_chat_history()

    user_input = st.chat_input("💬 Pitch your startup idea...")
    if user_input:
        handle_user_prompt(user_input)


if __name__ == "__main__":
    main()