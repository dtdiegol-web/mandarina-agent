# Predicción y Optimización de la Microencapsulación de Compuestos Bioactivos de Mandarina (*Citrus reticulata*)

![Mandarina (Citrus reticulata)](img/mandarina_citrus.jpg)

## Descripción del proyecto

Este proyecto tiene como objetivo diseñar, modelar, simular y optimizar la valorización integral de los subproductos de mandarina (*Citrus reticulata*) mediante la extracción secuencial de aceites esenciales (ricos en D-limoneno y terpenos) y flavonoides (hesperidina, narirutina, nobiletina y tangeretina), seguida de su microencapsulación por secado por aspersión empleando maltodextrina y goma arábiga como matriz encapsulante.

El enfoque integra fundamentos fisicoquímicos del secado por aspersión, diseño estadístico de experimentos (Metodología de Superficie de Respuesta con diseño Box-Behnken y Regresión Lineal Múltiple) y modelos de aprendizaje automático (*Machine Learning*) desplegados en una plataforma interactiva orientada a la toma de decisiones de proceso.

## Fases del proyecto

### Fase 1: Revisión bibliográfica y estado del arte

- Recopilar y sistematizar la literatura científica actualizada sobre extracción de aceites esenciales y flavonoides a partir de residuos de cítricos y mandarina (*Citrus reticulata*).
- Analizar las técnicas de microencapsulación por secado por aspersión con biopolímeros (maltodextrina, goma arábiga y sus mezclas sinérgicas) y sus rangos operativos críticos.
- Identificar, caracterizar y documentar los 10 mejores modelos matemáticos, estadísticos y de aprendizaje automático reportados para la predicción y optimización de procesos de extracción y microencapsulación en matrices cítricas.
- Establecer los fundamentos fisicoquímicos, variables de proceso (temperatura de entrada, relación núcleo-encapsulante, sólidos totales) y variables de respuesta (eficiencia de encapsulación, rendimiento y actividad antioxidante).

### Fase 2: Desarrollo de la aplicación interactiva en Streamlit

- Construir una aplicación web interactiva en Python utilizando Streamlit para la ingeniería y análisis del proceso de microencapsulación.
- Implementar módulos de predicción en tiempo real de la eficiencia de encapsulación, el rendimiento del proceso y la actividad antioxidante en función de las condiciones operativas y de formulación.
- Incorporar un simulador de parámetros de proceso que permita explorar escenarios operativos, analizar curvas de respuesta y evaluar zonas óptimas de secado por aspersión.
- Habilitar la comparación cuantitativa de los 10 modelos seleccionados (RSM/Box-Behnken, regresión lineal múltiple y algoritmos de aprendizaje automático) mediante métricas estandarizadas ($R^2$, $RMSE$, $MAE$, $MAPE$ y $RPD$).
- Integrar una interfaz para cargar conjuntos de datos experimentales propios, reentrenar o evaluar los algoritmos y diagnosticar residuos automáticamente.

### Fase 3: Calibración y validación del modelo óptimo

- Ejecutar el protocolo de calibración del modelo seleccionado con mayor capacidad predictiva y mejor equilibrio entre precisión, interpretabilidad y generalización.
- Ajustar hiperparámetros mediante validación cruzada robusta (LOOCV y $k$-fold repetida) para evitar sobreajuste en conjuntos experimentales de tamaño acotado.
- Realizar la validación experimental confirmatoria en el punto óptimo predicho, verificando intervalos de predicción al 95 %, pruebas de significancia estadística y errores relativos aceptables.
- Validar el desempeño funcional y la estabilidad acelerada de las microcápsulas óptimas obtenidas, cerrando el ciclo entre modelado computacional y verificación en laboratorio.

## Estructura del repositorio

- `README.md`: documentación general del proyecto y hoja de ruta en tres fases.
- `app/`: aplicación web interactiva y modular en Streamlit con identidad visual institucional de la Universidad Nacional Agraria La Molina (UNALM):
  - `app/.streamlit/config.toml`: configuración de tema institucional UNALM (verde `#006837`, dorado `#F2A900`, fondo blanco `#FFFFFF` y secundario `#F4F7F5`).
  - `app/app.py`: punto de entrada principal con encabezado institucional UNALM y barra lateral de navegación.
  - `app/requirements.txt`: lista de dependencias de Python requeridas para ejecutar la aplicación.
  - `app/sections/prediccion_encapsulacion.py`: calculadora interactiva de eficiencia de encapsulación y rendimiento con cuatro modelos (Box-Behnken, Logístico, MLR y Cinética Térmica) y clasificación de calidad del polvo.
  - `app/sections/simulador_proceso.py`: simulador visual del efecto de la temperatura de entrada y del material de pared (Maltodextrina frente a Goma Arábiga y mezcla MD:GA) sobre flavonoides, aceites esenciales, humedad y actividad antioxidante.
  - `app/sections/comparador_modelos.py`: tabla comparativa de los 10 modelos de la revisión bibliográfica con gráficos de barras y radar multicriterio.
  - `app/sections/simulador_ml.py`: entrenamiento y validación en vivo de Random Forest, Ridge y PLSR sobre datos experimentales en CSV o un dataset sintético de 120 corridas.
- `documentos/`: documentación técnica y científica de respaldo de la Fase 1:
  - [fundamentos_microencapsulacion_mandarina.md](documentos/fundamentos_microencapsulacion_mandarina.md): fundamentos fisicoquímicos de la valorización integral de *Citrus reticulata*, variables de proceso y respuesta, modelos matemáticos y protocolo de validación.
  - [revision_10_modelos_mandarina.md](documentos/revision_10_modelos_mandarina.md): revisión bibliográfica y síntesis comparativa de los 10 mejores modelos matemáticos y de aprendizaje automático (RSM/Box-Behnken, MLR, modelos logísticos, cinética de primer orden, difusión de Fick, PLSR, SVR, ANN, Random Forest y Gradient Boosting).
  - [extraccion_aceites_flavonoides_mandarina.md](documentos/extraccion_aceites_flavonoides_mandarina.md): extracción de aceites esenciales por destilación por arrastre de vapor y extracción hidroalcohólica de flavonoides (hesperidina y naringina), variables críticas y caracterización analítica (HPLC, FTIR, SEM y tamaño de partícula).
  - [encapsulantes_maltodextrina_goma_arabiga.md](documentos/encapsulantes_maltodextrina_goma_arabiga.md): análisis comparativo de maltodextrina y goma arábiga como materiales de pared en secado por aspersión, evaluando temperatura de transición vítrea ($T_g$), higroscopicidad, solubilidad y estabilidad oxidativa.
- `img/`: recursos gráficos verificados del proyecto, incluyendo `mandarina_citrus.jpg`.
- `.agent/rules/`: reglas obligatorias de redacción, idioma, formato e imagen de cabecera para documentos técnicos.
- `.agent/skills/`: habilidades operativas para la redacción y verificación de documentos técnicos del proyecto.

## Ejecución de la aplicación interactiva (Fase 2)

- Instalar las dependencias necesarias desde la raíz del proyecto:

```bash
pip install -r app/requirements.txt
```

- Ejecutar la aplicación en Streamlit desde la carpeta `app/` para aplicar automáticamente el tema institucional definido en `app/.streamlit/config.toml`:

```bash
cd app
streamlit run app.py
```

- Abrir en el navegador web la dirección local indicada por Streamlit (`http://localhost:8501`).

## Estándares de documentación técnica

- Todos los documentos técnicos del proyecto deben redactarse en español respetando todas las tildes y la letra ñ.
- Todas las listas deben emplear viñetas con guion (`- `).
- No se permite el uso de emoticones, símbolos decorativos ni líneas separadoras horizontales.
- Cada documento técnico debe incrustar la imagen local `img/mandarina_citrus.jpg` inmediatamente después del título principal.

