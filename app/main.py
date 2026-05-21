"""Streamlit chat UI — entry point for the RPA Operations Agent."""

import streamlit as st

from app.agent.orchestrator import AgentOrchestrator
from app.config import get_settings
from app.db.engine import get_session
from app.logging_config import setup_logging

# ── Setup ────────────────────────────────────────────────────────────────
settings = get_settings()
setup_logging(settings.log_level)

st.set_page_config(page_title="RPA Ops Agent", page_icon="🤖", layout="wide")
st.title("🤖 RPA Operations Agent")
st.caption("Monitor bot runs · Diagnose failures · Check VM health · Find runbooks")

# ── Session state ────────────────────────────────────────────────────────
if "agent" not in st.session_state:
    st.session_state.agent = AgentOrchestrator()
if "history" not in st.session_state:
    st.session_state.history = []        # OpenAI conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []       # Streamlit display messages

# ── Sidebar ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    st.text(f"Model: {settings.openai_model}")
    st.text(f"DB: {settings.postgres_host}:{settings.postgres_port}/{settings.postgres_db}")

    if st.button("🗑️ Clear conversation"):
        st.session_state.history = []
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.markdown("### 💡 Try asking:")
    example_prompts = [
        "Show me all failed bot runs in Prod this week",
        "Which VMs are offline right now?",
        "Create a P2 incident for the AA20-VCR SQL timeout",
        "Find the runbook for PAD upgrade",
        "Notify the CoE team about VM-East-03 being down",
    ]
    for prompt in example_prompts:
        st.markdown(f"- *{prompt}*")

# ── Chat display ─────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Chat input ───────────────────────────────────────────────────────────
if user_input := st.chat_input("Ask about bot runs, VMs, incidents, or runbooks..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            session = get_session()
            try:
                response = st.session_state.agent.run(
                    user_message=user_input,
                    conversation_history=st.session_state.history,
                    session=session,
                )
            finally:
                session.close()
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
