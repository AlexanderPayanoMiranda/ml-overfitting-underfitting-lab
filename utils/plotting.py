import plotly.graph_objects as go
import numpy as np


TRAIN_COLOR = "#2563EB"
TEST_COLOR = "#F97316"
MODEL_COLOR = "#DC2626"
TRUE_COLOR = "#16A34A"


def base_layout(title, x_title="Valor de x", y_title="Valor observado"):
    return dict(
        title=title,
        xaxis_title=x_title,
        yaxis_title=y_title,
        hovermode="closest",
        template="plotly_white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=45, r=25, t=65, b=45),
    )


def polynomial_figure(
    x_all,
    y_observed,
    y_true,
    x_train,
    y_train,
    x_test,
    y_test,
    predictions,
    reveal_test=False,
    show_true=False,
):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=x_train.ravel(),
            y=y_train,
            mode="markers",
            name="Datos de entrenamiento",
            marker=dict(color=TRAIN_COLOR, size=9),
        )
    )

    if reveal_test:
        fig.add_trace(
            go.Scatter(
                x=x_test.ravel(),
                y=y_test,
                mode="markers",
                name="Datos nuevos (test)",
                marker=dict(color=TEST_COLOR, size=9),
            )
        )

    order = np.argsort(x_all.ravel())
    fig.add_trace(
        go.Scatter(
            x=x_all.ravel()[order],
            y=predictions.ravel()[order],
            mode="lines",
            name="Curva del modelo",
            line=dict(color=MODEL_COLOR, width=3),
        )
    )

    if show_true:
        fig.add_trace(
            go.Scatter(
                x=x_all.ravel()[order],
                y=y_true[order],
                mode="lines",
                name="Tendencia real",
                line=dict(color=TRUE_COLOR, width=3, dash="dash"),
            )
        )

    fig.update_layout(**base_layout("Ajuste del modelo"))
    fig.update_xaxes(range=[-2.15, 2.15])
    fig.update_yaxes(title="Resultado observado")
    fig.update_layout(height=480)
    return fig


def u_curve_figure(degrees, train_errors, test_errors, selected_degree):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=degrees,
            y=train_errors,
            mode="lines+markers",
            name="Error de entrenamiento",
            line=dict(color=TRAIN_COLOR, width=3),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=degrees,
            y=test_errors,
            mode="lines+markers",
            name="Error con datos nuevos",
            line=dict(color=TEST_COLOR, width=3),
        )
    )
    fig.add_vline(
        x=selected_degree,
        line_width=2,
        line_dash="dot",
        line_color=MODEL_COLOR,
        annotation_text=f"Grado {selected_degree}",
        annotation_position="top",
    )
    fig.update_layout(
        **base_layout(
            "Curva de complejidad: entrenamiento frente a datos nuevos",
            x_title="Complejidad (grado del polinomio)",
            y_title="Error cuadrático medio",
        )
    )
    fig.update_layout(height=420)
    return fig
