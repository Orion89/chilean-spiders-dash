import dash_bootstrap_components as dbc
import pandas as pd
from dash import dcc, html

# -------------------------------------------------------------
# CARGA DE DATOS Y COMPONENTE DE TENDENCIAS
# -------------------------------------------------------------
try:
    trends_df = pd.read_csv("data/trends_df_tall_100926.csv")
    # Agrupar por nombre y sumar el volumen. Si suma 0, se deshabilita.
    volumen_total = trends_df.groupby("nombre")["volumen de búsqueda"].sum()
    nombres_sin_busquedas = volumen_total[volumen_total == 0].index.tolist()

    # Crear opciones del dropdown
    trends_options = [
        {
            "label": name.capitalize(),
            "value": name,
            "disabled": name in nombres_sin_busquedas,
        }
        for name in trends_df["nombre"].unique()
    ]
except Exception as e:
    print(f"Advertencia: No se pudo cargar el CSV de tendencias. {e}")
    trends_df = pd.DataFrame(columns=["date", "nombre", "volumen de búsqueda"])
    trends_options = []

trends_card = dbc.Card(
    [
        dbc.CardHeader(
            [
                html.I(className="bi bi-graph-up text-primary me-2"),
                "Tendencias de Búsqueda en Google (Chile)",
            ],
            className="fw-bold bg-light",
        ),
        dbc.CardBody(
            [
                # Texto explicativo en formato de alerta informativa para mantener limpieza visual
                dbc.Alert(
                    [
                        html.H6(
                            [
                                html.I(className="bi bi-info-circle-fill me-2"),
                                "¿Cómo interpretar este gráfico de tendencias?",
                            ],
                            className="alert-heading fw-bold mb-2",
                        ),
                        html.P(
                            "Los datos mostrados no corresponden a la cantidad exacta de búsquedas en Google, "
                            "sino a un índice de popularidad relativa en una escala de 0 a 100 para Chile.",
                            className="mb-2 small",
                        ),
                        html.Ul(
                            [
                                html.Li(
                                    "El valor 100 representa el punto de mayor interés registrado entre todas las palabras buscadas durante el período. Las demás cifras se calculan en proporción a ese punto máximo.",
                                    className="small",
                                ),
                                html.Li(
                                    "Un valor cercano a 0 indica que el término tuvo un volumen de búsquedas muy bajo en comparación con el resto.",
                                    className="small",
                                ),
                                html.Li(
                                    [
                                        html.Strong(
                                            "Nombres comunes vs. científicos: "
                                        ),
                                        'Al comparar términos, podrás notar que la gente suele buscar utilizando los nombres comunes (como "araña tigre" o "araña de rincón") con mucha más frecuencia que sus denominaciones científicas o taxonómicas (como Loxosceles laeta).',
                                    ],
                                    className="small",
                                ),
                            ],
                            className="mb-0",
                        ),
                    ],
                    color="info",
                    className="shadow-sm mb-4",
                ),
                # Selector de términos
                dcc.Dropdown(
                    id="trends-dropdown",
                    options=trends_options,
                    value=["araña de rincón"],  # Seleccionado por defecto
                    multi=True,
                    placeholder="Selecciona uno o más términos para comparar...",
                    className="mb-3 shadow-sm",
                ),
                # Contenedor del gráfico con un loader mientras carga
                dcc.Loading(
                    dcc.Graph(id="trends-graph", config={"displayModeBar": False}),
                    type="circle",
                    color="#0d6efd",
                ),
            ]
        ),
    ],
    className="shadow-sm mb-4",
)
