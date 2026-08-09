import streamlit as st

st.set_page_config(page_title="WondaCode Calculator")

# ---------------- STYLING ----------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@700&display=swap');

    .stApp {
        background-color: #0b3d0b;
    }
    h1, label, p, span, div {
        color: #f0f0f0 !important;
    }
    div.stButton > button {
        background-color: #145214;
        color: #f0f0f0;
        border: 1px solid #2e7d2e;
        border-radius: 8px;
        font-family: 'Montserrat', sans-serif;
        font-weight: 800;
        font-size: 30px;
        width: 100% !important;
        height: 60px;
        box-sizing: border-box;
    }
    div.stButton > button:hover {
        background-color: #1e6e1e;
        border: 1px solid #4caf50;
        color: #ffffff;
    }
    .calc-screen {
        background-color: #062606;
        border: 1px solid #2e7d2e;
        border-radius: 8px;
        padding: 20px;
        text-align: right;
        font-size: 32px;
        font-weight: 600;
        color: #f0f0f0;
        margin-bottom: 15px;
        min-height: 50px;
        word-wrap: break-word;
    }
    .st-key-clear_container button {
        width: 100% !important;
        height: 50px !important;
        background-color: #b02a2a !important;
        border: 1px solid #e04b4b !important;
        color: #ffffff !important;
    }
    .st-key-clear_container button:hover {
        background-color: #d13a3a !important;
        border: 1px solid #ff6b6b !important;
    }
    /* Keep the calculator grid side-by-side and aligned to the screen's width */
    div[data-testid="stHorizontalBlock"] {
        flex-wrap: nowrap !important;
        flex-direction: row !important;
        gap: 6px !important;
        width: 100% !important;
    }
    div[data-testid="stHorizontalBlock"] > div[data-testid="column"],
    div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
        width: 100% !important;
        min-width: 0 !important;
        flex: 1 1 0 !important;
        padding: 0 !important;
    }
    @media (max-width: 992px) {
        div[data-testid="stHorizontalBlock"] {
            flex-wrap: nowrap !important;
            flex-direction: row !important;
            width: 100% !important;
        }
        div[data-testid="stHorizontalBlock"] > div[data-testid="column"],
        div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
            width: 100% !important;
            min-width: 0 !important;
            flex: 1 1 0 !important;
        }
    }
    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        max-width: 700px !important;
        overflow-x: hidden;
    }
    body, html {
        overflow-x: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("WondaCode Calculator")

if "display" not in st.session_state:
    st.session_state["display"] = ""


def press(char):
    st.session_state["display"] += str(char)


def calculate():
    try:
        result = eval(st.session_state["display"])
        st.session_state["display"] = str(round(result, 4) if isinstance(result, float) else result)
    except ZeroDivisionError:
        st.session_state["display"] = "Cannot divide by 0"
    except Exception:
        st.session_state["display"] = "Error"


def clear():
    st.session_state["display"] = ""


# ---------------- SCREEN ----------------
st.markdown(f'<div class="calc-screen">{st.session_state["display"] or "0"}</div>', unsafe_allow_html=True)

with st.container(key="clear_container"):
    st.button("C  (clear)", on_click=clear, use_container_width=True)

# ---------------- BUTTON GRID ----------------
row1 = st.columns(4)
row1[0].button("1", on_click=press, args=("1",), use_container_width=True)
row1[1].button("2", on_click=press, args=("2",), use_container_width=True)
row1[2].button("3", on_click=press, args=("3",), use_container_width=True)
row1[3].button("+", on_click=press, args=("+",), use_container_width=True)

row2 = st.columns(4)
row2[0].button("4", on_click=press, args=("4",), use_container_width=True)
row2[1].button("5", on_click=press, args=("5",), use_container_width=True)
row2[2].button("6", on_click=press, args=("6",), use_container_width=True)
row2[3].button("-", on_click=press, args=("-",), use_container_width=True)

row3 = st.columns(4)
row3[0].button("7", on_click=press, args=("7",), use_container_width=True)
row3[1].button("8", on_click=press, args=("8",), use_container_width=True)
row3[2].button("9", on_click=press, args=("9",), use_container_width=True)
row3[3].button("*", on_click=press, args=("*",), use_container_width=True)

row4 = st.columns(4)
row4[0].button("0", on_click=press, args=("0",), use_container_width=True)
row4[1].button("=", on_click=calculate, use_container_width=True)
row4[2].button("rem", on_click=press, args=("%",), use_container_width=True)
row4[3].button("/", on_click=press, args=("/",), use_container_width=True)