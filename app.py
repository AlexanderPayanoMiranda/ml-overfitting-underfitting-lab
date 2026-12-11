import streamlit as st

from utils import init_session_state


st.set_page_config(
    page_title="ML Lab: Overfitting vs. Underfitting",
    page_icon="📈",
    layout="wide",
)
init_session_state()

st.title("Laboratorio Interactivo de ML: Overfitting vs. Underfitting")
st.caption("Aprende a distinguir entre memoria, ajuste útil y aprendizaje insuficiente.")

st.info(
    "**Objetivo de aprendizaje:** Al finalizar este módulo sabrás distinguir cuándo "
    "un modelo aprende patrones reales y cuándo memoriza el ruido."
)

st.subheader("Tu ruta de aprendizaje")
roadmap = [
    ("screen_1", "1", "La analogía", "Usa una situación cotidiana para reconocer los tres tipos de ajuste."),
    ("screen_2", "2", "Laboratorio visual", "Observa cómo cambia una curva al modificar su complejidad."),
    ("screen_3", "3", "Datos nuevos", "Comprueba por qué el rendimiento de entrenamiento no basta."),
    ("screen_4", "4", "Reto diagnóstico", "Aplica lo aprendido y obtén tu código de Moodle."),
]

cols = st.columns(4)
for col, (key, number, title, description) in zip(cols, roadmap):
    status = "✅ Completada" if st.session_state.progress[key] else "⬜ Pendiente"
    with col:
        st.markdown(f"### {number}. {title}")
        st.caption(status)
        st.write(description)

st.divider()
st.subheader("¿Cómo navegar?")
st.write(
    "Utiliza la barra lateral para abrir cada pantalla. Puedes volver atrás y "
    "revisar tus resultados sin perder el progreso de esta sesión."
)

if st.button("Empezar con la analogía", type="primary"):
    st.switch_page("pages/1_La_Analogia.py")
