import html
import streamlit as st
from agent import evaluate_idea, stream_idea_evaluation

# UI IMPROVEMENT: Changed the page icon and updated title for a modern SaaS feel
st.set_page_config(page_title="Validator.AI", page_icon="✨", layout="wide")

WELCOME_MESSAGE = """Hey there! I'm your AI investor 💼.

Pitch your startup idea in one message, and I will evaluate it across:
1. Market reality
2. Technical feasibility & differentiation
3. One high-impact improvement suggestion
"""

def apply_custom_styles() -> None:
    # UI IMPROVEMENT: Complete CSS overhaul for a modern, responsive Dark/Light theme
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        /* System-aware Dark/Light theme variables */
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

        /* App Background */
        [data-testid="stAppViewContainer"] {
            background-color: var(--bg-secondary) !important;
            background-image: radial-gradient(circle at 50% 0%, rgba(79, 70, 229, 0.05) 0%, transparent 60%);
        }

        /* Modern Hero Header */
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

        /* Assistant Chat Container */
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

        /* User Message Bubble Gradient */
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

        /* Sidebar Styling */[data-testid="stSidebar"] {
            border-right: 1px solid var(--border-color);
        }
        [data-testid="stSidebar"] .stButton > button {
            border-radius: 10px;
            font-weight: 500;
            transition: all 0.2s ease;
            border: 1px solid var(--border-color);
        }[data-testid="stSidebar"] .stButton > button:hover {
            transform: translateY(-2px);
            border-color: var(--primary);
            color: var(--primary);
        }

        /* Chat Input Area */
        [data-testid="stChatInput"] {
            padding-bottom: 2rem;
        }

        /* Animations */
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


def init_chat_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": WELCOME_MESSAGE}
        ]

    if "chat_sessions" not in st.session_state:
        st.session_state.chat_sessions = []

    if "active_chat" not in st.session_state:
        st.session_state.active_chat = None


def reset_chat() -> None:

    if len(st.session_state.messages) > 1:
        first_user_msg = next(
            (m["content"] for m in st.session_state.messages if m["role"] == "user"),
            "Untitled Chat"
        )

        st.session_state.chat_sessions.append({
            "title": first_user_msg[:40],
            "messages": st.session_state.messages.copy()
        })

    st.session_state.messages = [
        {"role": "assistant", "content": WELCOME_MESSAGE}
    ]

    st.session_state.active_chat = None


def render_sidebar() -> None:

    with st.sidebar:
        st.image("assets/logo.png", width=120)

        st.markdown(
            "<h2 style='text-align:center;margin-bottom:1.5rem;'>🚀 Validator.AI</h2>",
            unsafe_allow_html=True,
        )

        st.markdown("### 📊 Dashboard")

        st.info(
            "This AI agent acts like a Silicon Valley investor and evaluates startup ideas."
        )

        st.divider()

        if st.button("✨ Start New Idea", use_container_width=True):
            reset_chat()
            st.rerun()

        st.divider()

        st.markdown("### 💬 Chat History")

        history_container = st.container()

        with history_container:

            if not st.session_state.chat_sessions:
                st.caption("No previous chats yet.")

            else:
                for i, session in enumerate(st.session_state.chat_sessions):

                    is_active = st.session_state.active_chat == i

                    label = session["title"]

                    if is_active:
                        label = "🟣 " + label
                    else:
                        label = "⚪ " + label

                    if st.button(label, key=f"chat_{i}", use_container_width=True):

                        st.session_state.messages = session["messages"]
                        st.session_state.active_chat = i
                        st.rerun()

        st.divider()

        st.markdown("### 💡 Tips for success")

        st.success(
            "1. Be concise.\n"
            "2. State the exact problem.\n"
            "3. Mention your target audience."
        )

def render_chat_history() -> None:
    for message in st.session_state.messages:
        # UI IMPROVEMENT: Changed avatars to modern SaaS emojis (User / Magic Sparkles)
        avatar = "👤" if message["role"] == "user" else "✨"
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

    # UI IMPROVEMENT: Apply the modern avatars to the current interaction as well
    with st.chat_message("user", avatar="👤"):
        render_message_content("user", prompt)

    with st.chat_message("assistant", avatar="✨"):
        try:
            # UI IMPROVEMENT: Cleaned up the spinner text for a more professional feel
            with st.spinner("💡 Investor is analyzing your pitch..."):
                response = st.write_stream(stream_idea_evaluation(prompt))
        except Exception:
            try:
                with st.spinner("💡 Falling back to standard evaluation mode..."):
                    response = evaluate_idea(prompt)
                st.markdown(response)
            except Exception:
                response = (
                    "⚠️ I couldn't analyze that right now. "
                    "Please check your local model connection and try again."
                )
                st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})

def load_css():
    with open("assets/styles.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )    


def main() -> None:
    apply_custom_styles()
    init_chat_state()
    render_sidebar()
    load_css()

    # UI IMPROVEMENT: Only show the giant hero text when the conversation is fresh (ChatGPT style)
    if len(st.session_state.messages) == 1:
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
        # Add a subtle spacer if hero is hidden for perfect chat alignment
        st.write("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)

    render_chat_history()

    # UI IMPROVEMENT: Added a modern placeholder to the chat input
    user_input = st.chat_input("Message the AI Investor (e.g., 'An app that matches mentors with students...')")
    if user_input:
        handle_user_prompt(user_input)


if __name__ == "__main__":
    main()