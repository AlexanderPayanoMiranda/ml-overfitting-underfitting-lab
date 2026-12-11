import streamlit as st


SCREEN_NAMES = {
    "screen_1": "1. Analogía",
    "screen_2": "2. Laboratorio",
    "screen_3": "3. Datos nuevos",
    "screen_4": "4. Reto",
}


def init_session_state():
    """Initialize shared progress and quiz state for every Streamlit page."""
    if "progress" not in st.session_state:
        st.session_state.progress = {
            "screen_1": False,
            "screen_2": False,
            "screen_3": False,
            "screen_4": False,
        }
    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = 0

    st.sidebar.title("Tu progreso")
    completed = sum(st.session_state.progress.values())
    st.sidebar.progress(completed / 4)
    st.sidebar.caption(f"{completed} de 4 lecciones completadas")
    for key, label in SCREEN_NAMES.items():
        status = "✅" if st.session_state.progress[key] else "⬜"
        st.sidebar.write(f"{status} {label}")
