"""Módulo 1: Calculadora interactiva de predicción de eficiencia y rendimiento."""

import math
import numpy as np
import pandas as pd
import streamlit as st


ENCAPSULANTES = {
    "Maltodextrina (Pulpa / Flavonoides)": {
        "ee_base": 82.5,
        "r_base": 71.0,
        "t_opt_ee": 154.0,
        "t_opt_r": 162.0,
        "st_opt": 27.5,
        "tg_base": 148.0,
        "ea_kj": 46.0,
        "k0_factor": 1.00,
        "visc_pen": 0.14,
        "core_sens": 1.05,
        "nota": "Ideal para pulpa y extractos de flavonoides (alta Tg y excelente solubilidad).",
    },
    "Goma Arábiga (Aceites Esenciales)": {
        "ee_base": 86.0,
        "r_base": 65.5,
        "t_opt_ee": 162.0,
        "t_opt_r": 166.0,
        "st_opt": 23.0,
        "tg_base": 128.0,
        "ea_kj": 50.0,
        "k0_factor": 0.90,
        "visc_pen": 0.34,
        "core_sens": 0.85,
        "nota": "Óptima para aceites esenciales (alta capacidad emulsificante y retención de D-limoneno).",
    },
    "Mezcla Sinérgica MD:GA (70:30)": {
        "ee_base": 88.5,
        "r_base": 73.5,
        "t_opt_ee": 160.0,
        "t_opt_r": 165.0,
        "st_opt": 26.5,
        "tg_base": 140.0,
        "ea_kj": 52.0,
        "k0_factor": 0.85,
        "visc_pen": 0.20,
        "core_sens": 0.90,
        "nota": "Balance óptimo para co-encapsulación de aceites esenciales y flavonoides.",
    },
}


def predecir_box_behnken(
    t_in: float,
    rel_ne: float,
    st_pct: float,
    encapsulante: str,
) -> tuple[float, float]:
    """Modelo polinómico de segundo orden (RSM / diseño Box-Behnken)."""
    cfg = ENCAPSULANTES[encapsulante]
    x1 = (t_in - cfg["t_opt_ee"]) / 30.0
    x1_r = (t_in - cfg["t_opt_r"]) / 30.0
    x2 = (rel_ne - 0.15) / 0.075
    x3 = (st_pct - cfg["st_opt"]) / 10.0

    ee = (
        cfg["ee_base"]
        - 1.4 * x1
        - 5.2 * cfg["core_sens"] * x2
        + 1.8 * x3
        - 8.8 * (x1 ** 2)
        - 2.4 * (x2 ** 2)
        - (4.5 + 12.0 * cfg["visc_pen"]) * (x3 ** 2)
        - 1.9 * x1 * x2
        + 1.6 * x1 * x3
        - 1.1 * x2 * x3
    )

    rendimiento = (
        cfg["r_base"]
        + 2.8 * x1_r
        - 3.8 * x2
        + 2.2 * x3
        - 7.2 * (x1_r ** 2)
        - 1.6 * (x2 ** 2)
        - (5.0 + 15.0 * cfg["visc_pen"]) * (x3 ** 2)
        - 1.2 * x1_r * x2
        + 1.4 * x1_r * x3
    )

    return float(np.clip(ee, 25.0, 98.0)), float(np.clip(rendimiento, 20.0, 94.0))


def predecir_logistico(
    t_in: float,
    rel_ne: float,
    st_pct: float,
    encapsulante: str,
) -> tuple[float, float]:
    """Modelo logístico acotado en (0, 100 %) con penalización térmica y reológica."""
    cfg = ENCAPSULANTES[encapsulante]
    x1 = (t_in - cfg["t_opt_ee"]) / 30.0
    x2 = (rel_ne - 0.15) / 0.075
    x3 = (st_pct - cfg["st_opt"]) / 10.0

    z_ee = (
        math.log(cfg["ee_base"] / (100.0 - cfg["ee_base"]))
        - 0.12 * x1
        - 0.42 * cfg["core_sens"] * x2
        + 0.16 * x3
        - 0.65 * (x1 ** 2)
        - (0.38 + 0.9 * cfg["visc_pen"]) * (x3 ** 2)
    )
    ee = 100.0 / (1.0 + math.exp(-z_ee))

    z_r = (
        math.log(cfg["r_base"] / (100.0 - cfg["r_base"]))
        + 0.18 * x1
        - 0.28 * x2
        + 0.14 * x3
        - 0.46 * (x1 ** 2)
        - (0.35 + 1.1 * cfg["visc_pen"]) * (x3 ** 2)
    )
    rendimiento = 96.0 / (1.0 + math.exp(-z_r))

    return float(np.clip(ee, 25.0, 98.0)), float(np.clip(rendimiento, 20.0, 94.0))


def predecir_mlr(
    t_in: float,
    rel_ne: float,
    st_pct: float,
    encapsulante: str,
) -> tuple[float, float]:
    """Modelo base de Regresión Lineal Múltiple (primer orden)."""
    cfg = ENCAPSULANTES[encapsulante]
    x1 = (t_in - 160.0) / 30.0
    x2 = (rel_ne - 0.15) / 0.075
    x3 = (st_pct - 25.0) / 10.0

    ee = cfg["ee_base"] - 2.6 * x1 - 5.8 * cfg["core_sens"] * x2 + 2.4 * x3 - 2.0
    rendimiento = cfg["r_base"] + 3.4 * x1 - 4.0 * x2 + 2.1 * x3 - 1.5

    return float(np.clip(ee, 25.0, 98.0)), float(np.clip(rendimiento, 20.0, 94.0))


def predecir_cinetica_termica(
    t_in: float,
    rel_ne: float,
    st_pct: float,
    encapsulante: str,
) -> tuple[float, float]:
    """Modelo acoplado de cinética térmica de primer orden (Arrhenius) y formación de corteza."""
    cfg = ENCAPSULANTES[encapsulante]
    r_gas = 8.314
    t_out_c = 0.52 * t_in + 5.5 - 0.15 * (st_pct - 25.0)
    t_kelvin = t_out_c + 273.15
    t_ref_k = 360.15  # 87 °C referencia

    ea_j = cfg["ea_kj"] * 1000.0
    k_ref = 0.0085 * cfg["k0_factor"]
    k_t = k_ref * math.exp(-(ea_j / r_gas) * (1.0 / t_kelvin - 1.0 / t_ref_k))
    t_residencia = 16.0  # segundos en cámara

    retencion_termica = math.exp(-k_t * t_residencia)
    factor_corteza = 1.0 - 0.00055 * ((st_pct - cfg["st_opt"]) ** 2) - 0.00018 * max(0.0, 152.0 - t_in) ** 2
    factor_nucleo = 1.0 - 0.85 * cfg["core_sens"] * max(0.0, rel_ne - 0.10)

    ee = 97.0 * retencion_termica * factor_corteza * factor_nucleo
    evap_eff = 1.0 / (1.0 + math.exp(-(t_in - 134.0) / 11.0))
    penalizacion_visc = math.exp(-cfg["visc_pen"] * max(0.0, st_pct - cfg["st_opt"]) ** 1.35 * 0.05)
    rendimiento = (cfg["r_base"] + 8.5) * evap_eff * penalizacion_visc * (1.0 - 0.55 * max(0.0, rel_ne - 0.12))

    return float(np.clip(ee, 25.0, 98.0)), float(np.clip(rendimiento, 20.0, 94.0))


MODELOS_FUNC = {
    "Superficie de Respuesta (Box-Behnken)": predecir_box_behnken,
    "Modelo Logístico Acotado": predecir_logistico,
    "Regresión Lineal Múltiple (MLR)": predecir_mlr,
    "Cinética Térmica (1.er Orden / Arrhenius)": predecir_cinetica_termica,
}


def estimar_propiedades_complementarias(
    t_in: float,
    st_pct: float,
    encapsulante: str,
) -> tuple[float, float]:
    """Estima temperatura de salida (°C) y humedad residual (%) del polvo."""
    t_out = 0.52 * t_in + 5.5 - 0.15 * (st_pct - 25.0)
    base_hum = 3.6 if "Maltodextrina" in encapsulante else (4.1 if "Goma" in encapsulante else 3.8)
    humedad = base_hum - 0.042 * (t_in - 160.0) - 0.045 * (st_pct - 25.0)
    return float(t_out), float(np.clip(humedad, 1.8, 7.5))


def clasificar_calidad(ee: float, rendimiento: float, humedad: float) -> tuple[str, str, str]:
    """Clasifica la calidad tecnológica del polvo microencapsulado."""
    if ee >= 80.0 and rendimiento >= 65.0 and humedad <= 4.5:
        return (
            "Óptimo (Grado Industrial / Nutracéutico)",
            "unalm-quality-optimo",
            "Alta retención de compuestos bioactivos, buen rendimiento de recuperación y humedad segura (aw < 0.30).",
        )
    if ee >= 68.0 and rendimiento >= 52.0 and humedad <= 5.5:
        return (
            "Aceptable (Con margen de optimización)",
            "unalm-quality-aceptable",
            "Desempeño funcional satisfactorio; se recomienda ajustar temperatura de entrada o sólidos totales para elevar la eficiencia.",
        )
    return (
        "Subóptimo (Requiere recalibración de proceso)",
        "unalm-quality-suboptimo",
        "Riesgo de pérdida excesiva de bioactivos, pegajosidad en cámara o humedad elevada. Revise relación núcleo-encapsulante y temperatura.",
    )


def render() -> None:
    """Renderiza el módulo de predicción de encapsulación."""
    st.subheader("Predicción de Eficiencia de Encapsulación y Rendimiento de Secado")
    st.write(
        "Configure los parámetros operativos del secador por aspersión, el tipo de material "
        "de pared y el modelo matemático para predecir el desempeño de la microencapsulación "
        "de compuestos bioactivos de mandarina (Citrus reticulata)."
    )

    col_ctrl, col_res = st.columns([1.05, 1.35], gap="large")

    with col_ctrl:
        st.markdown("#### Parámetros de Proceso y Formulación")
        t_in = st.slider(
            "Temperatura del aire de entrada (°C)",
            min_value=130,
            max_value=190,
            value=160,
            step=1,
        )
        rel_ne = st.slider(
            "Relación núcleo-encapsulante (p/p)",
            min_value=0.10,
            max_value=0.30,
            value=0.15,
            step=0.01,
            help="Equivalente a 1:10 (0.10) hasta 1:3.3 (0.30) de masa de núcleo respecto a sólidos de pared.",
        )
        st_pct = st.slider(
            "Sólidos totales en la alimentación (% p/p)",
            min_value=15.0,
            max_value=35.0,
            value=25.0,
            step=0.5,
        )
        encapsulante = st.selectbox(
            "Tipo de material encapsulante",
            options=list(ENCAPSULANTES.keys()),
            index=2,
        )
        modelo = st.selectbox(
            "Modelo matemático de predicción",
            options=list(MODELOS_FUNC.keys()),
            index=0,
        )

        st.info(ENCAPSULANTES[encapsulante]["nota"])

    ee, rendimiento = MODELOS_FUNC[modelo](t_in, rel_ne, st_pct, encapsulante)
    t_out, humedad = estimar_propiedades_complementarias(t_in, st_pct, encapsulante)
    etiqueta_calidad, clase_css, detalle_calidad = clasificar_calidad(ee, rendimiento, humedad)

    with col_res:
        st.markdown("#### Resultados Predichos")
        m1, m2 = st.columns(2)
        m1.metric(
            label="Eficiencia de Encapsulación (EE)",
            value=f"{ee:.2f} %",
            delta=f"{ee - 80.0:+.2f} % frente al objetivo (80 %)",
        )
        m2.metric(
            label="Rendimiento de Secado (R)",
            value=f"{rendimiento:.2f} %",
            delta=f"{rendimiento - 65.0:+.2f} % frente al objetivo (65 %)",
        )

        m3, m4 = st.columns(2)
        m3.metric(
            label="Temperatura de Salida Estimada",
            value=f"{t_out:.1f} °C",
        )
        m4.metric(
            label="Humedad Residual Estimada",
            value=f"{humedad:.2f} %",
            delta="Adecuada (< 5 %)" if humedad < 5.0 else "Elevada (>= 5 %)",
            delta_color="normal" if humedad < 5.0 else "inverse",
        )

        st.markdown("#### Clasificación de Calidad del Polvo")
        st.markdown(
            f"""
            <div class="{clase_css}">
                <strong>Categoría:</strong> {etiqueta_calidad}<br/>
                <strong>Diagnóstico:</strong> {detalle_calidad}
            </div>
            """,
            unsafe_allow_html=True,
        )

        alertas = []
        if t_in > 180:
            alertas.append(
                "Temperatura de entrada superior a 180 °C: posible ruptura de cápsulas (ballooning) y degradación térmica de flavonoides."
            )
        if t_in < 140:
            alertas.append(
                "Temperatura de entrada inferior a 140 °C: mayor riesgo de humedad residual elevada y pegajosidad en cámara."
            )
        if rel_ne > 0.22:
            alertas.append(
                "Relación núcleo-encapsulante alta (> 0.22): incrementa el aceite superficial no encapsulado y reduce la estabilidad oxidativa."
            )
        if "Goma Arábiga" in encapsulante and st_pct > 28.0:
            alertas.append(
                "Sólidos totales > 28 % con Goma Arábiga pura: viscosidad elevada que puede dificultar la atomización."
            )
        if alertas:
            st.markdown("#### Recomendaciones Operativas")
            for alerta in alertas:
                st.warning(alerta)

    st.markdown("#### Comparación Instantánea entre los 4 Modelos para el Punto Operativo Actual")
    filas = []
    for nombre_m, func_m in MODELOS_FUNC.items():
        ee_m, r_m = func_m(t_in, rel_ne, st_pct, encapsulante)
        filas.append(
            {
                "Modelo": nombre_m,
                "Eficiencia de Encapsulación (%)": round(ee_m, 2),
                "Rendimiento de Secado (%)": round(r_m, 2),
            }
        )
    df_comp = pd.DataFrame(filas)
    col_t, col_g = st.columns([1.0, 1.2], gap="medium")
    with col_t:
        st.dataframe(df_comp, width="stretch", hide_index=True)
    with col_g:
        st.bar_chart(
            df_comp.set_index("Modelo"),
            color=["#006837", "#F2A900"],
        )

