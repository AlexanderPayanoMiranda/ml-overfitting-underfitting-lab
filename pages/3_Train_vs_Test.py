import numpy as np
import streamlit as st

from utils import init_session_state
from utils.data_generator import (
    evaluate_degree_curve,
    generate_dataset,
    fit_polynomial,
)
from utils.plotting import polynomial_figure, u_curve_figure


st.set_page_config(page_title="Entrenamiento frente a datos nuevos", page_icon="🔥", layout="wide")
init_session_state()

st.title("3. La prueba de fuego: datos nuevos")
st.write(
    "Primero observa el comportamiento sobre entrenamiento y luego revela datos "
    "que el modelo no utilizó."
)

degree = st.slider(
    "Complejidad del modelo (Grado del polinomio)",
    min_value=1,
    max_value=15,
    value=1,
)
reveal_test = st.toggle("Revelar Datos Nuevos (Test)", value=False)

(
    x_all,
    y_observed,
    y_true,
    x_train,
    y_train,
    x_test,
    y_test,
) = generate_dataset(n_samples=35, noise_level=0.25, seed=42)

model, _, _, train_mse, test_mse = fit_polynomial(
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
    reveal_test=reveal_test,
)
st.plotly_chart(fig, use_container_width=True)

metric_col1, metric_col2 = st.columns(2)
metric_col1.metric(
    "Error en Entrenamiento (Train)",
    f"{train_mse:.3f}",
)
metric_col2.metric(
    "Error en Datos Nuevos (Test)",
    f"{test_mse:.3f}",
)

if reveal_test:
    st.session_state.progress["screen_3"] = True
    if test_mse > train_mse * 1.5:
        st.warning(
            "El error con datos nuevos creció mucho. Esto puede indicar que el "
            "modelo aprendió detalles demasiado específicos."
        )
    else:
        st.success(
            "No hay una separación extrema entre ambos errores. Esto es una señal "
            "de mejor generalización."
        )

train_errors, test_errors = evaluate_degree_curve(
    n_samples=35, noise_level=0.25, seed=42
)
st.plotly_chart(
    u_curve_figure(
        list(range(1, 16)),
        train_errors,
        test_errors,
        degree,
    ),
    use_container_width=True,
)

st.info(
    "**Idea clave:** un error de entrenamiento muy bajo no garantiza éxito con "
    "datos nuevos. La prueba de generalización utiliza datos que el modelo no vio."
)
