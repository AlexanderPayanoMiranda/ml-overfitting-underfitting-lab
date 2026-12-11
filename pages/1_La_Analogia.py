import streamlit as st

from utils import init_session_state


st.set_page_config(page_title="La analogía del examen", page_icon="📚", layout="wide")
init_session_state()

st.title("1. La analogía del examen")
st.write(
    "Antes de hablar de modelos, observa cómo tres estudiantes se preparan para "
    "un mismo examen de Historia."
)

profiles = {
    "Estudiante A — Subajuste (Underfitting)": {
        "practice": 55,
        "test": 50,
        "detail": "Solo leyó el índice del libro.",
        "takeaway": "Es demasiado sencillo para comprender causas, relaciones y consecuencias.",
    },
    "Estudiante B — Buen Ajuste (Generalización)": {
        "practice": 82,
        "test": 78,
        "detail": "Entendió las causas y consecuencias.",
        "takeaway": "Aprendió patrones útiles y puede resolver preguntas nuevas.",
    },
    "Estudiante C — Sobreajuste (Overfitting)": {
        "practice": 100,
        "test": 40,
        "detail": "Memorizó palabra por palabra las 20 preguntas de la guía.",
        "takeaway": "Memorizó ejemplos concretos, pero no entendió el tema general.",
    },
}

selected = st.radio(
    "Elige un perfil para inspeccionarlo:",
    list(profiles.keys()),
)
profile = profiles[selected]

st.markdown(f"**Descripción:** {profile['detail']}")
col1, col2 = st.columns(2)
col1.metric("Nota en Práctica (Entrenamiento)", f"{profile['practice']}%")
col2.metric("Nota en Examen Real (Datos Nuevos)", f"{profile['test']}%")
st.success(profile["takeaway"])

st.divider()
st.subheader("Micro-check")
answer = st.radio(
    "¿Qué perfil muestra una generalización útil?",
    [
        "Estudiante A",
        "Estudiante B",
        "Estudiante C",
    ],
)

if st.button("Comprobar respuesta"):
    if answer == "Estudiante B":
        st.success(
            "¡Correcto! Entender patrones permite rendir bien con preguntas nuevas."
        )
        st.session_state.progress["screen_1"] = True
    else:
        st.warning(
            "Aún no. Busca el estudiante que combina buen rendimiento en práctica "
            "con éxito en preguntas nuevas."
        )

if st.session_state.progress["screen_1"]:
    if st.button("Continuar al laboratorio visual", type="primary"):
        st.switch_page("pages/2_Laboratorio_Visual.py")
