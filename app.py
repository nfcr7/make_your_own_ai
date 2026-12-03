import streamlit as st
import ollama
import time


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Genie — Your Local AI",
    page_icon="🧞",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    /* --------------------------------------------------------
       GENERAL
    -------------------------------------------------------- */

    .stApp {
        background:
            radial-gradient(
                circle at 50% 0%,
                rgba(100, 80, 180, 0.18),
                transparent 35%
            ),
            #09090f;
        color: #f5f5f7;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 5rem;
        max-width: 1000px;
    }


    /* --------------------------------------------------------
       GENIE HEADER
    -------------------------------------------------------- */

    .genie-header {
        text-align: center;
        padding: 20px 0;
    }

    .genie-logo {
        font-size: 80px;
    }

    .genie-title {
        font-size: 48px;
        font-weight: 800;
        letter-spacing: 6px;
        background: linear-gradient(90deg, #6a11cb, #2575fc, #f6d365);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .genie-slogan {
        color: #9b9ba7;
        font-size: 15px;
        margin-top: 8px;
        font-style: italic;
    }


    /* --------------------------------------------------------
       CHAT MESSAGES
    -------------------------------------------------------- */

    .user-label {
        font-size: 13px;
        font-weight: 600;
        color: #aaaab5;
        margin-bottom: 4px;
    }

    .assistant-label {
        font-size: 13px;
        font-weight: 600;
        color: #b9a7ff;
        margin-bottom: 4px;
    }


    /* --------------------------------------------------------
       WELCOME SCREEN
    -------------------------------------------------------- */

    .welcome-box {
        text-align: center;
        margin-top: 80px;
        margin-bottom: 30px;
    }

    .welcome-title {
        font-size: 28px;
        font-weight: 700;
    }

    .welcome-text {
        color: #9b9ba7;
        font-size: 16px;
    }


    /* --------------------------------------------------------
       SIDEBAR
    -------------------------------------------------------- */

    section[data-testid="stSidebar"] {
        background: #101018;
        border-right: 1px solid #242430;
    }

    section[data-testid="stSidebar"] h2 {
        color: #ffffff;
    }


    /* --------------------------------------------------------
       BUTTONS
    -------------------------------------------------------- */

    .stButton > button {
        border-radius: 12px;
        border: 1px solid #2c2c38;
        background: #15151f;
        color: white;
        transition: 0.2s;
    }

    .stButton > button:hover {
        border-color: #8d78ff;
        color: #ffffff;
    }


    /* --------------------------------------------------------
       CHAT INPUT
    -------------------------------------------------------- */

    div[data-testid="stChatInput"] {
        background: #11111a;
    }


    /* --------------------------------------------------------
       INFO CARDS
    -------------------------------------------------------- */

    .info-card {
        background: #11111a;
        border: 1px solid #262633;
        border-radius: 14px;
        padding: 14px;
        margin-top: 10px;
    }

    .info-title {
        font-size: 12px;
        color: #888895;
    }

    .info-value {
        font-size: 16px;
        font-weight: 600;
        margin-top: 3px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_stats" not in st.session_state:
    st.session_state.last_stats = None


# ============================================================
# SIDEBAR / SETTINGS
# ============================================================

with st.sidebar:

    st.markdown("## 🧞 Genie")
    st.caption("Local AI • Powered by Ollama")

    st.divider()

    st.markdown("### 🧠 Model")

    model = st.selectbox(
        "Choose model",
        ["qwen3:14b"],
        index=0
    )

    st.divider()

    st.markdown("### ⚙️ Generation")

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=2.0,
        value=0.7,
        step=0.1,
        help="Higher values make the responses more creative."
    )

    top_p = st.slider(
        "Top P",
        min_value=0.0,
        max_value=1.0,
        value=0.9,
        step=0.05,
        help="Controls the range of possible next tokens."
    )

    top_k = st.slider(
        "Top K",
        min_value=1,
        max_value=100,
        value=40,
        step=1,
        help="Limits the number of candidate tokens."
    )

    max_tokens = st.slider(
        "Max output tokens",
        min_value=128,
        max_value=8192,
        value=2048,
        step=128,
        help="Maximum length of the generated response."
    )

    st.divider()

    st.markdown("### 📝 System Prompt")

    system_prompt = st.text_area(
        "Genie's personality",
        value=(
            "You are Genie, a helpful, intelligent and friendly "
            "local AI assistant. Give clear and useful answers. "
            "Be natural and conversational."
        ),
        height=150
    )

    st.divider()

    st.markdown("### 🛠️ Conversation")

    if st.button("🧹 Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.last_stats = None
        st.rerun()

    st.divider()

    st.caption("🟢 Local model")
    st.caption("Qwen3:14B")
    st.caption("Running through Ollama")


# ============================================================
# HEADER
# (written as one joined string on purpose: no indentation and
#  no blank lines, so Streamlit doesn't show it as raw code)
# ============================================================

st.markdown(
    '<div class="genie-header">'
    '<div class="genie-logo">🧞</div>'
    '<div class="genie-title">GENIE</div>'
    '<div class="genie-slogan">Three wishes? Nah. Unlimited.</div>'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# WELCOME SCREEN
# ============================================================

if len(st.session_state.messages) == 0:

    st.markdown(
        '<div class="welcome-box">'
        '<div class="welcome-title">What is your wish? ✨</div>'
        '<div class="welcome-text">Ask Genie anything. Your AI runs locally on your PC.</div>'
        '</div>',
        unsafe_allow_html=True
    )


# ============================================================
# DISPLAY CHAT HISTORY
# ============================================================

for message in st.session_state.messages:

    role = message["role"]
    content = message["content"]

    with st.chat_message(role):

        if role == "assistant":
            st.markdown(
                '<div class="assistant-label">🧞 Genie</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                '<div class="user-label">You</div>',
                unsafe_allow_html=True
            )

        st.markdown(content)


# ============================================================
# CHAT INPUT
# ============================================================

prompt = st.chat_input("Make a wish... ✨")


# ============================================================
# GENERATE RESPONSE
# ============================================================

if prompt:

    # Add user message

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # Display user message

    with st.chat_message("user"):
        st.markdown(
            '<div class="user-label">You</div>',
            unsafe_allow_html=True
        )
        st.markdown(prompt)

    # Prepare messages for Ollama

    ollama_messages = [
        {"role": "system", "content": system_prompt}
    ]

    ollama_messages.extend(st.session_state.messages)

    # Generate assistant response

    with st.chat_message("assistant"):

        st.markdown(
            '<div class="assistant-label">🧞 Genie</div>',
            unsafe_allow_html=True
        )

        response_placeholder = st.empty()

        full_response = ""

        start_time = time.time()

        try:

            response = ollama.chat(
                model=model,
                messages=ollama_messages,
                stream=True,
                options={
                    "temperature": temperature,
                    "top_p": top_p,
                    "top_k": top_k,
                    "num_predict": max_tokens
                }
            )

            # Streaming

            for chunk in response:

                if "message" in chunk:

                    token = chunk["message"].get("content", "")

                    full_response += token

                    response_placeholder.markdown(full_response + "▌")

            # Remove cursor

            response_placeholder.markdown(full_response)

            # Statistics

            elapsed_time = time.time() - start_time

            st.session_state.last_stats = {
                "time": elapsed_time,
                "characters": len(full_response)
            }

        except Exception as e:

            st.error(
                f"❌ Error communicating with Ollama:\n\n{e}"
            )

            full_response = (
                "Sorry, I couldn't communicate with "
                "the local Qwen model."
            )

    # Save assistant response

    st.session_state.messages.append(
        {"role": "assistant", "content": full_response}
    )


# ============================================================
# RESPONSE INFORMATION
# ============================================================

if st.session_state.last_stats is not None:

    stats = st.session_state.last_stats

    st.caption(
        f"⚡ Generated locally • "
        f"{stats['time']:.1f}s • "
        f"{stats['characters']} characters"
    )