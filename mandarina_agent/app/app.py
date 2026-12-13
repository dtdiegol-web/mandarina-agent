"""Aplicación principal MandarinaAgentApp (UNALM)."""

from pathlib import Path
import sys

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from sections import (  # noqa: E402
    comparador_modelos,
    prediccion_encapsulacion,
    simulador_ml,
    simulador_proceso,
)


def configurar_pagina() -> None:
    """Configura la página y aplica estilos institucionales UNALM."""
    st.set_page_config(
        page_title="MandarinaAgentApp | UNALM",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.markdown(
        """
        <style>
            .unalm-header {
                background-color: #006837;
                border-bottom: 5px solid #F2A900;
                border-radius: 6px;
                padding: 1.35rem 1.8rem;
                margin-bottom: 1.5rem;
                color: #FFFFFF;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
            }
            .unalm-header-title {
                margin: 0;
                font-size: 1.65rem;
                font-weight: 700;
                letter-spacing: 0.2px;
                color: #FFFFFF;
            }
            .unalm-header-subtitle {
                margin: 0.35rem 0 0 0;
                font-size: 1.05rem;
                font-weight: 400;
                color: #F4F7F5;
            }
            .unalm-badge {
                display: inline-block;
                background-color: #F2A900;
                color: #1A1A1A;
                font-size: 0.78rem;
                font-weight: 700;
                padding: 0.18rem 0.6rem;
                border-radius: 4px;
                margin-bottom: 0.5rem;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }
            .unalm-card {
                background-color: #F4F7F5;
                border-left: 4px solid #006837;
                border-radius: 4px;
                padding: 1rem 1.2rem;
                margin-bottom: 1rem;
            }
            .unalm-quality-optimo {
                background-color: #E6F4EC;
                border-left: 5px solid #006837;
                padding: 0.9rem 1.1rem;
                border-radius: 4px;
                color: #1A1A1A;
            }
            .unalm-quality-aceptable {
                background-color: #FFF8E6;
                border-left: 5px solid #F2A900;
                padding: 0.9rem 1.1rem;
                border-radius: 4px;
                color: #1A1A1A;
            }
            .unalm-quality-suboptimo {
                background-color: #FDECEC;
                border-left: 5px solid #B71C1C;
                padding: 0.9rem 1.1rem;
                border-radius: 4px;
                color: #1A1A1A;
            }
            .unalm-footer {
                margin-top: 2.2rem;
                padding-top: 0.9rem;
                border-top: 1px solid #D5E2DA;
                color: #4A5550;
                font-size: 0.85rem;
            }
        </style>
        <div class="unalm-header">
            <div class="unalm-badge">Fase 2 · Plataforma Interactiva de Ingeniería de Procesos</div>
            <h1 class="unalm-header-title">Universidad Nacional Agraria La Molina (UNALM)</h1>
            <p class="unalm-header-subtitle">
                MandarinaAgentApp: Optimización y Predicción de Microencapsulación en Mandarina
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def renderizar_sidebar() -> str:
    """Construye la barra lateral de navegación institucional."""
    with st.sidebar:
        img_path = PROJECT_ROOT / "img" / "mandarina_citrus.jpg"
        if img_path.exists():
            st.image(
                str(img_path),
                caption="Mandarina (Citrus reticulata)",
                width="stretch",
            )

        st.markdown("### Navegación de Módulos")
        modulo = st.radio(
            label="Seleccione un módulo de trabajo:",
            options=[
                "Predicción de Encapsulación",
                "Simulador de Proceso",
                "Comparador de los 10 Modelos",
                "Simulador de Machine Learning",
            ],
            index=0,
        )

        st.markdown("### Información del Proyecto")
        st.markdown(
            """
            <div class="unalm-card">
                <strong>Sistema estudiado:</strong> Valorización de <em>Citrus reticulata</em><br/>
                <strong>Bioactivos:</strong> Aceites esenciales (D-limoneno) y flavonoides (hesperidina, naringina)<br/>
                <strong>Materiales de pared:</strong> Maltodextrina y Goma Arábiga<br/>
                <strong>Operación unitaria:</strong> Secado por aspersión
            </div>
            """,
            unsafe_allow_html=True,
        )

    return modulo


def main() -> None:
    """Punto de entrada principal de la aplicación."""
    configurar_pagina()
    modulo_seleccionado = renderizar_sidebar()

    if modulo_seleccionado == "Predicción de Encapsulación":
        prediccion_encapsulacion.render()
    elif modulo_seleccionado == "Simulador de Proceso":
        simulador_proceso.render()
    elif modulo_seleccionado == "Comparador de los 10 Modelos":
        comparador_modelos.render()
    elif modulo_seleccionado == "Simulador de Machine Learning":
        simulador_ml.render()

    st.markdown(
        """
        <div class="unalm-footer">
            Universidad Nacional Agraria La Molina (UNALM) · MandarinaAgentApp ·
            Modelado, Simulación y Optimización de Microencapsulación de <em>Citrus reticulata</em>.
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()

