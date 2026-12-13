"""Módulo 3: Comparador bibliográfico de los 10 mejores modelos para mandarina."""

import math
import pandas as pd
import streamlit as st


MODELOS_DATA = [
    {
        "Modelo": "RSM / Box-Behnken",
        "Tipo de modelo": "Estadístico (DoE)",
        "Variables de entrada": "T_in, relación núcleo-pared, sólidos totales, MD:GA, caudal",
        "R² reportado": 0.94,
        "Rango R² bibliográfico": "0.90 - 0.97",
        "Precisión (0-10)": 9.4,
        "No linealidad (0-10)": 7.5,
        "Interpretabilidad (0-10)": 9.0,
        "Muestra pequeña (0-10)": 9.5,
        "Escalabilidad (0-10)": 6.5,
    },
    {
        "Modelo": "Regresión Lineal Múltiple (MLR)",
        "Tipo de modelo": "Estadístico lineal",
        "Variables de entrada": "T_in, T_out, sólidos totales, relación núcleo-pared, viscosidad",
        "R² reportado": 0.81,
        "Rango R² bibliográfico": "0.74 - 0.86",
        "Precisión (0-10)": 8.1,
        "No linealidad (0-10)": 3.0,
        "Interpretabilidad (0-10)": 10.0,
        "Muestra pequeña (0-10)": 9.0,
        "Escalabilidad (0-10)": 5.5,
    },
    {
        "Modelo": "Modelos Logísticos",
        "Tipo de modelo": "Paramétrico acotado",
        "Variables de entrada": "T_in, relación núcleo-pared, sólidos totales, humedad, aw",
        "R² reportado": 0.88,
        "Rango R² bibliográfico": "0.84 - 0.92",
        "Precisión (0-10)": 8.8,
        "No linealidad (0-10)": 6.8,
        "Interpretabilidad (0-10)": 8.5,
        "Muestra pequeña (0-10)": 8.5,
        "Escalabilidad (0-10)": 6.0,
    },
    {
        "Modelo": "Cinética Térmica (1.er Orden)",
        "Tipo de modelo": "Fenomenológico",
        "Variables de entrada": "Concentración inicial, temperatura (K), tiempo, aw",
        "R² reportado": 0.91,
        "Rango R² bibliográfico": "0.87 - 0.95",
        "Precisión (0-10)": 9.1,
        "No linealidad (0-10)": 7.0,
        "Interpretabilidad (0-10)": 9.8,
        "Muestra pequeña (0-10)": 9.0,
        "Escalabilidad (0-10)": 7.0,
    },
    {
        "Modelo": "Difusión de Fick",
        "Tipo de modelo": "Fenomenológico",
        "Variables de entrada": "Radio de partícula, difusividad efectiva, tiempo, sólidos totales",
        "R² reportado": 0.90,
        "Rango R² bibliográfico": "0.85 - 0.94",
        "Precisión (0-10)": 9.0,
        "No linealidad (0-10)": 7.8,
        "Interpretabilidad (0-10)": 9.5,
        "Muestra pequeña (0-10)": 8.8,
        "Escalabilidad (0-10)": 6.8,
    },
    {
        "Modelo": "PLSR (Mínimos Cuadrados Parciales)",
        "Tipo de modelo": "Multivariado latente",
        "Variables de entrada": "Variables de proceso colineales + espectros FTIR / perfiles HPLC",
        "R² reportado": 0.92,
        "Rango R² bibliográfico": "0.88 - 0.95",
        "Precisión (0-10)": 9.2,
        "No linealidad (0-10)": 6.0,
        "Interpretabilidad (0-10)": 8.2,
        "Muestra pequeña (0-10)": 8.8,
        "Escalabilidad (0-10)": 8.5,
    },
    {
        "Modelo": "SVR (Kernel RBF)",
        "Tipo de modelo": "Machine Learning",
        "Variables de entrada": "T_in, relación núcleo-pared, sólidos totales, MD:GA, d3,2",
        "R² reportado": 0.95,
        "Rango R² bibliográfico": "0.92 - 0.97",
        "Precisión (0-10)": 9.5,
        "No linealidad (0-10)": 9.0,
        "Interpretabilidad (0-10)": 6.0,
        "Muestra pequeña (0-10)": 9.2,
        "Escalabilidad (0-10)": 8.2,
    },
    {
        "Modelo": "Redes Neuronales Artificiales (ANN)",
        "Tipo de modelo": "Machine Learning",
        "Variables de entrada": "T_in, T_out, sólidos totales, relación núcleo-pared, MD:GA, caudal",
        "R² reportado": 0.97,
        "Rango R² bibliográfico": "0.94 - 0.99",
        "Precisión (0-10)": 9.7,
        "No linealidad (0-10)": 9.8,
        "Interpretabilidad (0-10)": 4.5,
        "Muestra pequeña (0-10)": 6.2,
        "Escalabilidad (0-10)": 9.4,
    },
    {
        "Modelo": "Random Forest (RF)",
        "Tipo de modelo": "Machine Learning",
        "Variables de entrada": "Variables continuas de secado + tipo de encapsulante y variedad",
        "R² reportado": 0.95,
        "Rango R² bibliográfico": "0.91 - 0.97",
        "Precisión (0-10)": 9.5,
        "No linealidad (0-10)": 9.2,
        "Interpretabilidad (0-10)": 6.8,
        "Muestra pequeña (0-10)": 6.8,
        "Escalabilidad (0-10)": 9.5,
    },
    {
        "Modelo": "Gradient Boosting (XGBoost/LightGBM)",
        "Tipo de modelo": "Machine Learning",
        "Variables de entrada": "Variables de extracción, emulsión y secado (tabulares mixtas)",
        "R² reportado": 0.98,
        "Rango R² bibliográfico": "0.95 - 0.99",
        "Precisión (0-10)": 9.8,
        "No linealidad (0-10)": 9.8,
        "Interpretabilidad (0-10)": 6.5,
        "Muestra pequeña (0-10)": 6.5,
        "Escalabilidad (0-10)": 9.8,
    },
]


def generar_svg_radar(df_sel: pd.DataFrame, dimensiones: list[str]) -> str:
    """Genera un gráfico de radar vectorial (SVG) con paleta institucional UNALM."""
    width, height = 560, 420
    cx, cy = 280, 205
    radio_max = 135
    n_dim = len(dimensiones)
    colores = ["#006837", "#F2A900", "#1F5A8A", "#8E3B46", "#5E548E"]

    elementos = [
        f'<svg viewBox="0 0 {width} {height}" width="100%" height="{height}" xmlns="http://www.w3.org/2000/svg" style="background:#FFFFFF;border:1px solid #E2EAE5;border-radius:6px;">'
    ]

    # Anillos concéntricos de referencia (2, 4, 6, 8, 10)
    for nivel in [2, 4, 6, 8, 10]:
        r = radio_max * (nivel / 10.0)
        pts = []
        for idx in range(n_dim):
            ang = -math.pi / 2 + 2 * math.pi * idx / n_dim
            pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
        elementos.append(
            f'<polygon points="{" ".join(pts)}" fill="none" stroke="#DCE5DF" stroke-width="1"/>'
        )
        elementos.append(
            f'<text x="{cx + 4}" y="{cy - r + 11:.1f}" font-size="10" fill="#6B7A72" font-family="sans-serif">{nivel}</text>'
        )

    # Ejes y etiquetas
    etiquetas_cortas = [d.replace(" (0-10)", "") for d in dimensiones]
    for idx, etiqueta in enumerate(etiquetas_cortas):
        ang = -math.pi / 2 + 2 * math.pi * idx / n_dim
        x_end = cx + radio_max * math.cos(ang)
        y_end = cy + radio_max * math.sin(ang)
        elementos.append(
            f'<line x1="{cx}" y1="{cy}" x2="{x_end:.1f}" y2="{y_end:.1f}" stroke="#CBD8D0" stroke-width="1"/>'
        )
        x_lbl = cx + (radio_max + 26) * math.cos(ang)
        y_lbl = cy + (radio_max + 20) * math.sin(ang)
        anchor = "middle"
        if math.cos(ang) > 0.25:
            anchor = "start"
        elif math.cos(ang) < -0.25:
            anchor = "end"
        elementos.append(
            f'<text x="{x_lbl:.1f}" y="{y_lbl:.1f}" text-anchor="{anchor}" font-size="11.5" font-weight="600" fill="#1A1A1A" font-family="sans-serif">{etiqueta}</text>'
        )

    # Polígonos por modelo
    leyenda_items = []
    for i, (_, fila) in enumerate(df_sel.iterrows()):
        color = colores[i % len(colores)]
        pts = []
        for idx, dim in enumerate(dimensiones):
            valor = float(fila[dim])
            r = radio_max * (valor / 10.0)
            ang = -math.pi / 2 + 2 * math.pi * idx / n_dim
            pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
        elementos.append(
            f'<polygon points="{" ".join(pts)}" fill="{color}" fill-opacity="0.16" stroke="{color}" stroke-width="2.2"/>'
        )
        leyenda_items.append((fila["Modelo"], color))

    # Leyenda inferior
    x_leg = 20
    y_leg = height - 28
    for nombre, color in leyenda_items:
        elementos.append(
            f'<rect x="{x_leg}" y="{y_leg - 9}" width="11" height="11" fill="{color}" rx="2"/>'
        )
        etiqueta = nombre if len(nombre) <= 22 else nombre[:20] + "..."
        elementos.append(
            f'<text x="{x_leg + 15}" y="{y_leg}" font-size="10.5" fill="#1A1A1A" font-family="sans-serif">{etiqueta}</text>'
        )
        x_leg += 135
        if x_leg > width - 120:
            x_leg = 20
            y_leg += 15

    elementos.append("</svg>")
    return "\n".join(elementos)


def render() -> None:
    """Renderiza el comparador bibliográfico de los 10 modelos."""
    st.subheader("Comparador Bibliográfico de los 10 Mejores Modelos")
    st.write(
        "Síntesis cuantitativa basada en la revisión bibliográfica del proyecto "
        "(documentos/revision_10_modelos_mandarina.md) para predicción de eficiencia "
        "de encapsulación, rendimiento y retención de bioactivos en cítricos y mandarina."
    )

    df = pd.DataFrame(MODELOS_DATA)

    tipos_disponibles = sorted(df["Tipo de modelo"].unique().tolist())
    tipos_sel = st.multiselect(
        "Filtrar por tipo de modelo:",
        options=tipos_disponibles,
        default=tipos_disponibles,
    )
    df_filtrado = df[df["Tipo de modelo"].isin(tipos_sel)] if tipos_sel else df

    st.markdown("#### Tabla Comparativa de Modelos Reportados")
    st.dataframe(
        df_filtrado[
            [
                "Modelo",
                "Tipo de modelo",
                "Variables de entrada",
                "R² reportado",
                "Rango R² bibliográfico",
            ]
        ],
        width="stretch",
        hide_index=True,
    )

    col_bar, col_rad = st.columns([1.05, 1.15], gap="large")

    with col_bar:
        st.markdown("#### Desempeño Predictivo (R² Reportado)")
        df_bar = df_filtrado.sort_values("R² reportado", ascending=False).set_index("Modelo")[["R² reportado"]]
        st.bar_chart(df_bar, color="#006837")

    with col_rad:
        st.markdown("#### Gráfico de Radar Multicriterio")
        modelos_radar = st.multiselect(
            "Seleccione entre 2 y 4 modelos para comparar en radar:",
            options=df["Modelo"].tolist(),
            default=[
                "RSM / Box-Behnken",
                "SVR (Kernel RBF)",
                "Gradient Boosting (XGBoost/LightGBM)",
                "Regresión Lineal Múltiple (MLR)",
            ],
            max_selections=4,
        )
        dimensiones = [
            "Precisión (0-10)",
            "No linealidad (0-10)",
            "Interpretabilidad (0-10)",
            "Muestra pequeña (0-10)",
            "Escalabilidad (0-10)",
        ]
        if len(modelos_radar) >= 1:
            df_rad = df[df["Modelo"].isin(modelos_radar)]
            svg_html = generar_svg_radar(df_rad, dimensiones)
            st.markdown(svg_html, unsafe_allow_html=True)
        else:
            st.info("Seleccione al menos un modelo para visualizar el gráfico de radar.")

    st.markdown("#### Recomendación de Selección por Etapa del Proyecto")
    st.markdown(
        """
        <div class="unalm-card">
            <strong>Diseños Box-Behnken puros (15–25 corridas):</strong> combinar RSM / Box-Behnken con SVR (RBF) y PLSR.<br/>
            <strong>Bases experimentales ampliadas (>= 40 corridas):</strong> priorizar Gradient Boosting, Random Forest y ANN regularizada.<br/>
            <strong>Estudios de vida útil y liberación controlada:</strong> acoplar Cinética de 1.er Orden (Arrhenius) y Difusión de Fick.
        </div>
        """,
        unsafe_allow_html=True,
    )

