"""Módulo 2: Simulador visual del efecto de la temperatura y el material de pared."""

import numpy as np
import pandas as pd
import streamlit as st


def simular_curvas_temperatura(
    temperaturas: np.ndarray,
    solidos_totales: float,
    relacion_ne: float,
    material: str,
) -> pd.DataFrame:
    """Simula respuestas fisicoquímicas frente a temperatura de entrada."""
    st_dev = (solidos_totales - 25.0) / 10.0
    ne_dev = (relacion_ne - 0.15) / 0.075

    if material == "Maltodextrina":
        ret_flav = 89.5 - 0.0115 * (temperaturas - 148.0) ** 2 - 0.08 * np.maximum(0, temperaturas - 165.0) + 1.5 * st_dev - 1.8 * ne_dev
        ret_ae = 54.0 - 0.0085 * (temperaturas - 156.0) ** 2 + 1.8 * st_dev - 5.2 * ne_dev
        humedad = 3.4 - 0.043 * (temperaturas - 160.0) - 0.45 * st_dev
        act_antiox = 87.0 - 0.0105 * (temperaturas - 150.0) ** 2 - 0.10 * np.maximum(0, temperaturas - 168.0) + 1.2 * st_dev - 1.5 * ne_dev
    elif material == "Goma Arábiga":
        ret_flav = 86.0 - 0.0100 * (temperaturas - 152.0) ** 2 - 0.07 * np.maximum(0, temperaturas - 168.0) + 0.8 * st_dev - 1.6 * ne_dev
        ret_ae = 87.5 - 0.0110 * (temperaturas - 162.0) ** 2 - 0.09 * np.maximum(0, temperaturas - 172.0) + 1.2 * st_dev - 3.6 * ne_dev - 2.2 * np.maximum(0, st_dev) ** 2
        humedad = 4.0 - 0.040 * (temperaturas - 160.0) - 0.35 * st_dev
        act_antiox = 85.5 - 0.0095 * (temperaturas - 154.0) ** 2 - 0.08 * np.maximum(0, temperaturas - 170.0) + 0.9 * st_dev - 1.4 * ne_dev
    else:  # Mezcla MD:GA (70:30)
        ret_flav = 91.0 - 0.0095 * (temperaturas - 152.0) ** 2 - 0.06 * np.maximum(0, temperaturas - 168.0) + 1.6 * st_dev - 1.5 * ne_dev
        ret_ae = 84.5 - 0.0098 * (temperaturas - 160.0) ** 2 - 0.07 * np.maximum(0, temperaturas - 172.0) + 1.6 * st_dev - 3.9 * ne_dev
        humedad = 3.6 - 0.042 * (temperaturas - 160.0) - 0.40 * st_dev
        act_antiox = 90.0 - 0.0090 * (temperaturas - 154.0) ** 2 - 0.07 * np.maximum(0, temperaturas - 170.0) + 1.4 * st_dev - 1.3 * ne_dev

    return pd.DataFrame(
        {
            "Temperatura (°C)": temperaturas,
            "Material de pared": material,
            "Retención de Flavonoides (%)": np.round(np.clip(ret_flav, 30.0, 98.0), 2),
            "Retención de Aceites Esenciales (%)": np.round(np.clip(ret_ae, 20.0, 96.0), 2),
            "Humedad Residual (%)": np.round(np.clip(humedad, 1.8, 7.5), 2),
            "Actividad Antioxidante Retenida (%)": np.round(np.clip(act_antiox, 35.0, 98.0), 2),
        }
    )


def render() -> None:
    """Renderiza el simulador de proceso de secado por aspersión."""
    st.subheader("Simulador de Proceso: Efecto de la Temperatura y el Material de Pared")
    st.write(
        "Explore cómo la temperatura del aire de entrada (130–190 °C) y la selección entre "
        "Maltodextrina y Goma Arábiga modifican la retención de flavonoides, la retención de "
        "aceites esenciales, la humedad residual y la actividad antioxidante."
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        rango_temp = st.slider(
            "Rango de temperatura (°C)",
            min_value=130,
            max_value=190,
            value=(130, 190),
            step=5,
        )
    with c2:
        solidos = st.slider(
            "Sólidos totales (% p/p)",
            min_value=15.0,
            max_value=35.0,
            value=25.0,
            step=1.0,
        )
    with c3:
        rel_ne = st.slider(
            "Relación núcleo-pared (p/p)",
            min_value=0.10,
            max_value=0.25,
            value=0.15,
            step=0.01,
        )
    with c4:
        incluir_mezcla = st.checkbox(
            "Incluir Mezcla MD:GA (70:30)",
            value=True,
        )

    t_min, t_max = rango_temp
    if t_min == t_max:
        temperaturas = np.array([t_min], dtype=float)
    else:
        temperaturas = np.arange(t_min, t_max + 1, 5, dtype=float)

    materiales = ["Maltodextrina", "Goma Arábiga"]
    if incluir_mezcla:
        materiales.append("Mezcla MD:GA (70:30)")

    dfs = [simular_curvas_temperatura(temperaturas, solidos, rel_ne, mat) for mat in materiales]
    df_total = pd.concat(dfs, ignore_index=True)

    colores_base = ["#006837", "#F2A900", "#2C5E8A"][: len(materiales)]

    tab_flav, tab_ae, tab_hum, tab_aa = st.tabs(
        [
            "Retención de Flavonoides",
            "Retención de Aceites Esenciales",
            "Humedad Residual",
            "Actividad Antioxidante",
        ]
    )

    def graficar_variable(columna: str, descripcion: str) -> None:
        st.caption(descripcion)
        df_piv = df_total.pivot(index="Temperatura (°C)", columns="Material de pared", values=columna)
        st.line_chart(df_piv, color=colores_base)

    with tab_flav:
        graficar_variable(
            "Retención de Flavonoides (%)",
            "La Maltodextrina (DE 10–15) y la mezcla MD:GA maximizan la protección de hesperidina y naringina entre 145 y 160 °C.",
        )

    with tab_ae:
        graficar_variable(
            "Retención de Aceites Esenciales (%)",
            "La Goma Arábiga supera ampliamente a la Maltodextrina pura en retención de D-limoneno gracias a su actividad emulsificante.",
        )

    with tab_hum:
        graficar_variable(
            "Humedad Residual (%)",
            "El aumento de la temperatura reduce la humedad residual por debajo del umbral crítico del 5 % (aw < 0.30).",
        )

    with tab_aa:
        graficar_variable(
            "Actividad Antioxidante Retenida (%)",
            "La actividad antioxidante (DPPH/ABTS) alcanza su máximo entre 145 y 160 °C y decae por degradación térmica sobre 175 °C.",
        )

    st.markdown("#### Comparación Directa a una Temperatura de Referencia")
    t_ref = st.select_slider(
        "Seleccione una temperatura específica para comparar materiales (°C)",
        options=[int(t) for t in temperaturas],
        value=int(temperaturas[len(temperaturas) // 2]),
    )
    df_ref = df_total[df_total["Temperatura (°C)"] == float(t_ref)].set_index("Material de pared")
    st.bar_chart(
        df_ref[
            [
                "Retención de Flavonoides (%)",
                "Retención de Aceites Esenciales (%)",
                "Actividad Antioxidante Retenida (%)",
            ]
        ],
        color=["#006837", "#F2A900", "#3B7A57"],
    )

    st.markdown("#### Tabla Completa de Resultados Simulados")
    st.dataframe(df_total, width="stretch", hide_index=True)

    csv_bytes = df_total.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Descargar tabla simulada en CSV",
        data=csv_bytes,
        file_name="simulacion_proceso_mandarina.csv",
        mime="text/csv",
    )

