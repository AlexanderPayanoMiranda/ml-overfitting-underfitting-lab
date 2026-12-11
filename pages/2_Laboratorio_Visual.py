import streamlit as st

from utils import init_session_state
from utils.data_generator import generate_dataset, fit_polynomial
from utils.plotting import polynomial_figure


st.set_page_config(page_title="Laboratorio visual", page_icon="🧪", layout="wide")
init_session_state()

st.title("2. Laboratorio de complejidad")
st.write(
    "Cambia la complejidad y observa cómo el modelo intenta describir una tendencia "
    "curva a partir de datos ruidosos."
)

degree = st.slider(
    "Complejidad del modelo (Grado del polinomio)",
    min_value=1,
    max_value=15,
    value=1,
)
noise_level = st.slider(
    "Nivel de ruido en los datos",
    min_value=0.05,
    max_value=0.60,
    value=0.25,
    step=0.05,
)
show_true = st.checkbox(
    "Mostrar la tendencia real oculta (sin ruido)",
    value=False,
)

(
    x_all,
    y_observed,
    y_true,
    x_train,
    y_train,
    x_test,
    y_test,
) = generate_dataset(n_samples=35, noise_level=noise_level, seed=42)

model, train_predictions, _, _, _ = fit_polynomial(
    x_train, y_train, x_test, y_test, degree
)
all_predictions = model.predict(x_all)

fig = polynomial_figure(
    x_all,
    y_observed,
    y_true,
    x_train,
    y_train,
    x_test,
    y_test,
    all_predictions,
    reveal_test=False,
    show_true=show_true,
)
st.plotly_chart(fig, use_container_width=True)

if degree <= 2:
    st.warning(
        "**Subajuste (Underfitting).** El modelo es demasiado simple o rígido "
        "para captar la forma natural de la curva."
    )
elif degree <= 5:
    st.success(
        "**Punto óptimo (Buen ajuste).** El modelo captura el patrón principal "
        "sin seguir cada variación aleatoria."
    )
else:
    st.error(
        "**Sobreajuste (Overfitting).** La curva se retuerce para tocar casi todos "
        "los puntos y termina memorizando ruido."
    )

st.caption(
    f"Los datos visibles son los mismos del entrenamiento. "
    f"Se usó el grado {degree}."
)

if st.button("¡Entendido! Marcar lección como completada"):
    st.session_state.progress["screen_2"] = True
    st.success("Lección completada.")

if st.session_state.progress["screen_2"]:
    if st.button("Continuar a datos nuevos", type="primary"):
        st.switch_page("pages/3_Train_vs_Test.py")
