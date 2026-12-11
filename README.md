# Laboratorio Interactivo de ML: Overfitting vs. Underfitting

## Caso de estudio

Este laboratorio reduce la ansiedad matemática alrededor del aprendizaje automático
mediante una ruta visual, breve y progresiva. Los estudiantes primero comparan
perfiles de preparación para un examen, luego manipulan la complejidad de un modelo
polinomial y finalmente diagnostican escenarios reales. El objetivo es ayudarles a
reconocer el subajuste, el buen ajuste y el sobreajuste sin depender de fórmulas
dificultosas.

## Diseño instruccional

- **Andamiaje:** avanza desde una analogía cotidiana hasta gráficos y diagnóstico aplicado.
- **Aprendizaje activo:** el usuario modifica controles, revela datos nuevos y selecciona respuestas.
- **Taxonomía de Bloom:** se trabaja desde recordar y comprender hasta aplicar y diagnosticar.
- **Evaluación formativa:** cada pantalla ofrece retroalimentación inmediata y el progreso se conserva durante la navegación.

## Arquitectura técnica

- **Streamlit:** navegación multipágina y gestión de estado.
- **NumPy:** generación determinista del conjunto sintético.
- **scikit-learn:** características polinomiales, regresión lineal y cálculo de MSE.
- **Plotly:** gráficos interactivos con zoom, hover y controles visuales.

```text
app.py
pages/
utils/
```

La utilidad `utils/__init__.py` inicia el progreso compartido y el indicador lateral.
`utils/data_generator.py` genera los datos y ajusta modelos polinomiales.
`utils/plotting.py` centraliza los colores y componentes Plotly.

## Ejecutar localmente

1. Crear y activar un entorno virtual.
2. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Iniciar la aplicación:

   ```bash
   streamlit run app.py
   ```
