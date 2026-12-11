import streamlit as st

from utils import init_session_state


st.set_page_config(page_title="Reto diagnóstico", page_icon="🏁", layout="wide")
init_session_state()

st.title("4. Reto diagnóstico y cierre LMS")

questions = [
    {
        "title": "Escenario 1 — Ventas",
        "prompt": (
            "Un modelo logra 99.4% de precisión con datos históricos del año pasado, "
            "pero falla 45% en las ventas de este mes. ¿Qué ocurre y qué ayuda?"
        ),
        "options": [
            "Memoriza patrones pasados; simplificar el modelo o regularizar.",
            "Tiene subajuste; eliminar toda la información disponible.",
            "Tiene buen ajuste; no necesita cambios.",
        ],
        "answer": "Memoriza patrones pasados; simplificar el modelo o regularizar.",
        "feedback": (
            "Es sobreajuste: el modelo se ajustó demasiado a datos históricos "
            "específicos. Reducir complejidad o regularizar puede mejorar "
            "el desempeño futuro."
        ),
    },
    {
        "title": "Escenario 2 — Viviendas",
        "prompt": (
            "Un modelo predice casi el mismo precio sin importar los metros cuadrados "
            "ni el barrio. ¿Cuál es el diagnóstico?"
        ),
        "options": [
            "Sobreajuste",
            "Subajuste",
            "Generalización perfecta",
        ],
        "answer": "Subajuste",
        "feedback": (
            "Es subajuste: el modelo es demasiado simple y no aprovecha variables "
            "importantes para separar precios diferentes."
        ),
    },
    {
        "title": "Escenario 3 — Buenas prácticas",
        "prompt": "¿Por qué separamos datos en Train y Test?",
        "options": [
            "Para evaluar el modelo con datos que no utilizó al entrenarse.",
            "Para duplicar el tamaño del conjunto de datos.",
            "Para que el modelo memorice más ejemplos.",
        ],
        "answer": "Para evaluar el modelo con datos que no utilizó al entrenarse.",
        "feedback": (
            "Correcto: el conjunto Test simula datos nuevos y permite estimar si "
            "el modelo realmente generaliza."
        ),
    },
]

answers = []
for index, question in enumerate(questions):
    st.subheader(question["title"])
    st.write(question["prompt"])
    selected = st.radio(
        "Selecciona una respuesta:",
        question["options"],
        key=f"scenario_{index}",
    )
    answers.append(selected)
    if st.button(f"Comprobar escenario {index + 1}", key=f"check_{index}"):
        if selected == question["answer"]:
            st.success(question["feedback"])
        else:
            st.error(
                "Respuesta incorrecta. Revisa: ¿el modelo es demasiado simple, "
                "demasiado específico o generaliza bien?"
            )

all_correct = all(
    selected == question["answer"]
    for selected, question in zip(answers, questions)
)

if all_correct:
    st.session_state.quiz_score = 3
    st.session_state.progress["screen_4"] = True
    st.balloons()
    st.success("¡Diagnóstico completo! Has terminado las cuatro actividades.")

    st.markdown(
        """
### Código de verificación Moodle
**`ML-LAB-OVERFIT-2026`**

Copia y pega este código en tu cuestionario o tarea de Moodle.
"""
    )
    receipt = (
        "CERTIFICADO DE FINALIZACIÓN\n"
        "Laboratorio: Overfitting vs. Underfitting\n"
        "Progreso: 4 de 4 actividades\n"
        "Puntuación del reto: 3 de 3\n"
        "Código Moodle: ML-LAB-OVERFIT-2026\n"
    )
    st.download_button(
        "Descargar comprobante .txt",
        data=receipt,
        file_name="comprobante_ml_overfitting.txt",
        mime="text/plain",
    )

completed = sum(st.session_state.progress.values())
st.caption(f"Progreso actual: {completed}/4 lecciones")
