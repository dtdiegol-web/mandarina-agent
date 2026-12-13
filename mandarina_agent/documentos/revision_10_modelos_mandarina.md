# Revisión Bibliográfica de los 10 Mejores Modelos Matemáticos y de Aprendizaje Automático para la Microencapsulación de Compuestos Bioactivos de Mandarina (*Citrus reticulata*)

![Mandarina (Citrus reticulata)](../img/mandarina_citrus.jpg)

## 1. Introducción

La predicción precisa de la eficiencia de encapsulación ($EE$), el rendimiento del secado por aspersión ($R$) y la retención de compuestos bioactivos (aceites esenciales ricos en D-limoneno y flavonoides como hesperidina y naringina) en subproductos de cítricos y mandarina (*Citrus reticulata*) constituye un desafío multivariado altamente no lineal. Durante la atomización y deshidratación convergen fenómenos acoplados de transferencia simultánea de calor y masa, reología de emulsiones, transición vítrea y cinética de degradación térmica.

En la literatura especializada de ingeniería de alimentos y procesos químicos se identifican diez enfoques de modelado consolidados que abarcan desde modelos estadísticos clásicos y fenomenológicos hasta algoritmos avanzados de aprendizaje automático (*Machine Learning*). Esta revisión sistematiza sus variables de entrada, formulaciones matemáticas, ventajas, limitaciones y ámbitos óptimos de aplicación como base para el desarrollo comparativo de la Fase 2 del proyecto.

## 2. Descripción Detallada de los 10 Modelos Seleccionados

### 2.1 Metodología de Superficie de Respuesta (RSM) con Diseño Box-Behnken (BBD)

La Metodología de Superficie de Respuesta acoplada al diseño Box-Behnken es el estándar experimental más extendido para optimizar el secado por aspersión de aceites esenciales y extractos fenólicos de cítricos, ya que permite estimar efectos cuadráticos e interacciones dobles sin evaluar combinaciones extremas simultáneas (vértices del espacio experimental).

- **Variables de entrada típicas:** temperatura del aire de entrada ($T_{\text{in}}$), relación núcleo-encapsulante ($R_{N:E}$), concentración de sólidos totales ($ST$), relación másica maltodextrina:goma arábiga (MD:GA) y caudal de alimentación ($Q_f$).
- **Formulación matemática:**

$$Y = \beta_0 + \sum_{i=1}^{k} \beta_i x_i + \sum_{i=1}^{k} \beta_{ii} x_i^2 + \sum_{i=1}^{k-1} \sum_{j=i+1}^{k} \beta_{ij} x_i x_j + \varepsilon$$

donde $Y$ es la variable de respuesta ($EE$, $R$ o actividad antioxidante $AA$), $x_i$ son los factores codificados en el intervalo $[-1, +1]$, $\beta_0$ es el término independiente, $\beta_i$, $\beta_{ii}$ y $\beta_{ij}$ representan los coeficientes lineales, cuadráticos y de interacción, respectivamente, y $\varepsilon$ es el error experimental aleatorio.
- **Ventajas:** requiere un número reducido de corridas experimentales ($N = 2k(k-1) + n_c$, típicamente 15 a 17 ensayos para $k=3$); ofrece alta interpretabilidad mediante ANOVA, superficies de respuesta 3D y gráficos de contorno; permite optimización multi-respuesta con la función de deseabilidad de Derringer y Suich.
- **Limitaciones:** restringido a aproximaciones polinómicas de segundo orden; pierde precisión fuera de la región experimental codificada (baja capacidad de extrapolación) y no captura no linealidades abruptas o interacciones de orden superior.

### 2.2 Regresión Lineal Múltiple (MLR)

La Regresión Lineal Múltiple establece una relación lineal directa entre un conjunto de variables operativas y cada propiedad de calidad del polvo microencapsulado. Se emplea habitualmente como modelo base (*baseline*) de referencia frente a modelos no lineales.

- **Variables de entrada típicas:** $T_{\text{in}}$, temperatura de salida ($T_{\text{out}}$), $ST$, $R_{N:E}$, viscosidad aparente de la emulsión ($\eta$) y tamaño medio de gota ($d_{3,2}$).
- **Formulación matemática:**

$$\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}, \qquad \hat{\boldsymbol{\beta}} = (\mathbf{X}^\top \mathbf{X})^{-1}\mathbf{X}^\top \mathbf{y}$$

donde $\mathbf{y} \in \mathbb{R}^{n}$ es el vector de observaciones, $\mathbf{X} \in \mathbb{R}^{n \times (p+1)}$ es la matriz de diseño con intercepto, $\boldsymbol{\beta}$ es el vector de parámetros estimados por mínimos cuadrados ordinarios (OLS) y $\boldsymbol{\varepsilon}$ el vector de residuos.
- **Ventajas:** máxima transparencia e interpretabilidad física de los coeficientes; cálculo analítico inmediato; permite inferencia estadística rigurosa (intervalos de confianza, pruebas $t$ y $F$, diagnóstico de multicolinealidad mediante VIF).
- **Limitaciones:** presenta subajuste (*underfitting*) ante relaciones curvilíneas propias del secado por aspersión (por ejemplo, máximos intermedios de $EE$ respecto a $T_{\text{in}}$ o $ST$) y es sensible a valores atípicos y a la colinealidad entre variables como $T_{\text{in}}$ y $T_{\text{out}}$.

### 2.3 Modelos Logísticos (Curvas Sigmoidales y Regresión Logística)

Los modelos logísticos se utilizan en microencapsulación de bioactivos cítricos bajo dos enfoques: modelado sigmoidal de respuestas acotadas en el intervalo $(0, 100\,\%)$ como la eficiencia de encapsulación o la liberación acumulada, y clasificación logística de la aceptabilidad tecnológica del polvo (por ejemplo, probabilidad de alcanzar $EE \ge 80\,\%$ o ausencia de pegajosidad).

- **Variables de entrada típicas:** $T_{\text{in}}$, $R_{N:E}$, $ST$, humedad residual ($X_w$), actividad de agua ($a_w$) y tiempo de almacenamiento ($t$).
- **Formulación matemática:** para una respuesta acotada $Y \in (0, Y_{\max})$ o probabilidad de cumplimiento $P(Y=1 \mid \mathbf{x})$:

$$Y(\mathbf{x}) = \frac{Y_{\max}}{1 + \exp\!\left(-\left(\beta_0 + \sum_{i=1}^{p} \beta_i x_i\right)\right)}, \qquad \ln\!\left(\frac{p}{1 - p}\right) = \beta_0 + \sum_{i=1}^{p} \beta_i x_i$$

donde $Y_{\max}$ es la asíntota superior teórica (por ejemplo, $100\,\%$ de encapsulación o retención), $p$ es la probabilidad de éxito y $\beta_i$ son los coeficientes estimados por máxima verosimilitud o mínimos cuadrados no lineales.
- **Ventajas:** garantiza físicamente que las predicciones de $EE$, rendimiento porcentual o retención permanezcan dentro de límites realistas $[0, 100\,\%]$, evitando valores imposibles que pueden arrojar modelos polinómicos o lineales; captura saturación asintótica.
- **Limitaciones:** su forma monotónica sigmoidal no representa de manera directa respuestas con máximo interior seguido de caída (como la degradación térmica a temperaturas excesivas), a menos que se incorporen términos cuadráticos en el exponente.

### 2.4 Cinética de Degradación Térmica de Primer Orden

Es el modelo fenomenológico de referencia para cuantificar la pérdida térmica de flavonoides (hesperidina, narirutina, nobiletina), vitamina C y actividad antioxidante durante el secado por aspersión y el almacenamiento acelerado de microcápsulas de mandarina.

- **Variables de entrada típicas:** concentración inicial del bioactivo ($C_0$), temperatura del aire o de almacenamiento ($T$ en kelvin), tiempo de residencia o almacenamiento ($t$) y actividad de agua ($a_w$).
- **Formulación matemática:** la velocidad de degradación y su dependencia térmica mediante la ecuación de Arrhenius se expresan como:

$$\frac{dC}{dt} = -k \, C \quad \Longrightarrow \quad C(t) = C_0 \exp(-k \, t), \qquad t_{1/2} = \frac{\ln 2}{k}$$

$$k(T) = k_0 \exp\!\left(-\frac{E_a}{R_g \, T}\right)$$

donde $C(t)$ es la concentración remanente en el tiempo $t$, $k$ es la constante cinética de degradación ($\text{s}^{-1}$ o $\text{d}^{-1}$), $t_{1/2}$ es el tiempo de vida media, $k_0$ es el factor preexponencial, $E_a$ es la energía de activación ($\text{J/mol}$) y $R_g = 8.314\,\text{J/(mol}\cdot\text{K)}$ es la constante universal de los gases.
- **Ventajas:** posee fundamento mecanístico sólido; permite proyectar la vida útil en almacenamiento a partir de ensayos acelerados y cuantificar el efecto protector de la matriz MD:GA mediante el incremento de $E_a$ y $t_{1/2}$ frente al extracto libre.
- **Limitaciones:** asume homogeneidad de temperatura y humedad en la partícula; durante el secado rápido por aspersión, la variación simultánea de humedad y $T_g$ puede causar desviaciones hacia cinéticas fraccionales o modelo de Weibull.

### 2.5 Modelo de Difusión de Fick

La segunda ley de Fick describe tanto la transferencia de masa de agua y compuestos volátiles (D-limoneno) durante la deshidratación de la gota atomizada (base de la teoría de difusión selectiva) como la cinética de liberación controlada de aceites esenciales y flavonoides desde microcápsulas esféricas.

- **Variables de entrada típicas:** radio medio de la gota o microcápsula ($R_p$), coeficiente de difusión efectivo del agua o del bioactivo ($D_{\text{eff}}$), tiempo ($t$), humedad inicial y de equilibrio, y contenido de sólidos.
- **Formulación matemática:** para difusión radial en una partícula esférica de radio $R_p$ con difusividad efectiva constante:

$$\frac{\partial C}{\partial t} = \frac{1}{r^2} \frac{\partial}{\partial r}\left( r^2 D_{\text{eff}} \frac{\partial C}{\partial r} \right)$$

Cuya solución analítica para la fracción retenida o liberada ($M_t / M_\infty$) viene dada por la serie de Crank:

$$\frac{M_t}{M_\infty} = 1 - \frac{6}{\pi^2} \sum_{n=1}^{\infty} \frac{1}{n^2} \exp\!\left(-\frac{D_{\text{eff}} \, n^2 \pi^2 \, t}{R_p^2}\right)$$

donde $r$ es la coordenada radial ($\text{m}$), $M_t$ es la masa difundida al tiempo $t$ y $M_\infty$ es la masa total en el equilibrio.
- **Ventajas:** ofrece explicación física directa de cómo el tamaño de partícula ($R_p$) y la formación de la costra polimérica (reducción de $D_{\text{eff}}$) controlan la retención de D-limoneno y la liberación sostenida de flavonoides.
- **Limitaciones:** requiere estimar $D_{\text{eff}}$ (que en realidad depende fuertemente de la concentración local de agua y del estado vítreo); la geometría real de las microcápsulas secadas por aspersión suele presentar concavidades o arrugamiento que desvían la hipótesis de esfera rígida perfecta.

### 2.6 Regresión por Mínimos Cuadrados Parciales (PLSR)

La Regresión por Mínimos Cuadrados Parciales proyecta simultáneamente las variables predictoras y las variables de respuesta hacia un subespacio de variables latentes ortogonales que maximizan la covarianza entre entradas y salidas. Es ampliamente empleada cuando existen variables correlacionadas o datos espectroscópicos (FTIR, NIR) junto con parámetros de proceso.

- **Variables de entrada típicas:** bloques combinados de variables de proceso ($T_{\text{in}}$, $T_{\text{out}}$, $ST$, $R_{N:E}$, viscosidad, tamaño de gota) y espectros FTIR/UV-Vis o perfiles cromatográficos.
- **Formulación matemática:** descomposición bilineal de las matrices centradas $\mathbf{X}$ e $\mathbf{Y}$:

$$\mathbf{X} = \mathbf{T}\mathbf{P}^\top + \mathbf{E}, \qquad \mathbf{Y} = \mathbf{U}\mathbf{Q}^\top + \mathbf{F}, \qquad \mathbf{U} = \mathbf{T}\mathbf{B} + \mathbf{H}$$

donde $\mathbf{T}$ y $\mathbf{U}$ son las matrices de puntuaciones (*scores*) latentes, $\mathbf{P}$ y $\mathbf{Q}$ son las matrices de cargas (*loadings*), $\mathbf{B}$ es la matriz diagonal de regresión interna y $\mathbf{E}$, $\mathbf{F}$ y $\mathbf{H}$ son matrices residuales.
- **Ventajas:** maneja eficazmente alta multicolinealidad y escenarios con más variables que observaciones ($p > n$); permite modelado multi-respuesta simultáneo ($EE$, $R$ y $AA$ en un solo modelo) e identifica las variables más influyentes mediante el índice VIP (*Variable Importance in Projection*).
- **Limitaciones:** es inherentemente lineal en el espacio de variables latentes; para capturar curvaturas pronunciadas requiere expansión polinómica previa de $\mathbf{X}$ o variantes no lineales (Kernel-PLS).

### 2.7 Máquinas de Vectores de Soporte para Regresión (SVR)

Las Máquinas de Vectores de Soporte para Regresión buscan una función plana en un espacio de características de alta dimensión (mediante el truco del *kernel*) que minimice el error fuera de un margen de tolerancia $\epsilon$, ofreciendo excelente capacidad de generalización en conjuntos experimentales pequeños de secado por aspersión.

- **Variables de entrada típicas:** $T_{\text{in}}$, $R_{N:E}$, $ST$, relación MD:GA, $Q_f$, presión de atomización y propiedades de la emulsión ($d_{3,2}$, potencial zeta).
- **Formulación matemática:** la función de predicción con *kernel* radial gaussiano (RBF) se define como:

$$\hat{y}(\mathbf{x}) = \sum_{i=1}^{n} (\alpha_i - \alpha_i^*) \, K(\mathbf{x}_i, \mathbf{x}) + b, \qquad K(\mathbf{x}_i, \mathbf{x}) = \exp\!\left(-\gamma \|\mathbf{x}_i - \mathbf{x}\|^2\right)$$

sujeta a la minimización de la función de pérdida $\epsilon$-insensible regularizada por el parámetro de penalización $C$, donde $\alpha_i, \alpha_i^* \ge 0$ son los multiplicadores de Lagrange asociados a los vectores de soporte y $b$ es el sesgo.
- **Ventajas:** sobresale en muestras experimentales pequeñas o medianas ($n = 15\text{–}60$); su formulación de optimización convexa garantiza solución global única (sin mínimos locales); alta robustez frente a ruido experimental y valores atípicos.
- **Limitaciones:** requiere ajuste cuidadoso de tres hiperparámetros ($C$, $\epsilon$, $\gamma$) y escalado estricto de las variables de entrada; menor interpretabilidad directa que RSM o MLR.

### 2.8 Redes Neuronales Artificiales (ANN – Perceptrón Multicapa, MLP)

Las Redes Neuronales Artificiales de tipo Perceptrón Multicapa constituyen aproximadores universales de funciones no lineales, ampliamente documentados en la literatura como alternativa superior a RSM cuando se dispone de diseños experimentales ampliados o múltiples variables fisicoquímicas acopladas.

- **Variables de entrada típicas:** $T_{\text{in}}$, $T_{\text{out}}$, $R_{N:E}$, $ST$, relación MD:GA, caudal de alimentación, flujo de aire de atomización y parámetros de emulsificación.
- **Formulación matemática:** para una red con una capa oculta de $h$ neuronas y activación no lineal $\phi(\cdot)$ (como tangente hiperbólica `tanh` o `ReLU`):

$$\hat{y}(\mathbf{x}) = \sum_{j=1}^{h} w_j^{(2)} \, \phi\!\left( \sum_{i=1}^{p} w_{ji}^{(1)} x_i + b_j^{(1)} \right) + b^{(2)}$$

donde $w_{ji}^{(1)}$ y $w_j^{(2)}$ son los pesos sinápticos de las capas oculta y de salida, y $b_j^{(1)}$, $b^{(2)}$ son los sesgos, optimizados minimizando el error cuadrático medio regularizado ($L_2$) mediante algoritmos como Levenberg-Marquardt, Adam o L-BFGS.
- **Ventajas:** modela relaciones altamente no lineales y multi-respuesta simultáneamente sin imponer una forma polinómica fija; suele alcanzar $R^2 > 0.95$ y errores $RMSE$ inferiores a RSM cuando se entrena adecuadamente.
- **Limitaciones:** alto riesgo de sobreajuste (*overfitting*) en conjuntos pequeños ($n < 25$) si no se aplica regularización estricta y validación cruzada; comportamiento de caja negra que demanda herramientas de interpretabilidad (*SHAP* o análisis de sensibilidad) y presenta sensibilidad a la inicialización de pesos.

### 2.9 Bosques Aleatorios (Random Forest, RF)

Random Forest es un método de ensamble basado en *bagging* que entrena un conjunto de $M$ árboles de decisión de regresión sobre submuestras *bootstrap* y subconjuntos aleatorios de variables, promediando sus predicciones para reducir la varianza.

- **Variables de entrada típicas:** variables continuas y categóricas combinadas (por ejemplo, tipo de biopolímero, variedad de mandarina, método de extracción, $T_{\text{in}}$, $R_{N:E}$, $ST$, relación MD:GA).
- **Formulación matemática:**

$$\hat{y}_{\text{RF}}(\mathbf{x}) = \frac{1}{M} \sum_{m=1}^{M} T_m(\mathbf{x}; \Theta_m)$$

donde $T_m(\mathbf{x}; \Theta_m)$ es el $m$-ésimo árbol de regresión entrenado con la muestra *bootstrap* y selección aleatoria de atributos caracterizada por $\Theta_m$.
- **Ventajas:** maneja variables numéricas y categóricas sin requerir normalización; altamente resistente a ruido y multicolinealidad; proporciona métricas nativas de importancia de variables y estimación del error fuera de bolsa (*Out-Of-Bag*, OOB).
- **Limitaciones:** genera predicciones escalonadas (no diferenciables ni suaves, lo que dificulta optimización por gradiente) e incapacidad estructural para extrapolar más allá del rango de los datos de entrenamiento; su precisión cae si el número de corridas experimentales es muy bajo ($n < 25$).

### 2.10 Potenciación del Gradiente (Gradient Boosting: XGBoost / LightGBM)

Los modelos de Gradient Boosting (como XGBoost y LightGBM) construyen un ensamble secuencial de árboles de decisión poco profundos donde cada nuevo árbol se ajusta al gradiente negativo de la función de pérdida residual acumulada por los árboles previos, incorporando regularización explícita.

- **Variables de entrada típicas:** conjuntos tabulares heterogéneos que combinan variables de extracción, formulación de emulsión y operación de secado por aspersión, provenientes de diseños propios o metaanálisis bibliográficos.
- **Formulación matemática:** la predicción en la iteración $M$ minimiza una función objetivo regularizada:

$$\hat{y}_i^{(M)} = \sum_{m=1}^{M} \eta \, f_m(\mathbf{x}_i), \qquad \mathcal{L} = \sum_{i=1}^{n} l(y_i, \hat{y}_i) + \sum_{m=1}^{M} \Omega(f_m)$$

donde $\eta$ es la tasa de aprendizaje (*learning rate*), $f_m$ es el $m$-ésimo árbol de regresión, $l(\cdot)$ es la pérdida cuadrática y $\Omega(f_m) = \gamma_T T_{\text{hojas}} + \frac{1}{2}\lambda \|\mathbf{w}\|^2$ penaliza el número de hojas y la magnitud de sus pesos.
- **Ventajas:** desempeño predictivo de vanguardia en datos tabulares de ingeniería de procesos; maneja valores faltantes de forma nativa; captura interacciones complejas de orden superior y se integra de manera exacta con valores SHAP (*TreeSHAP*) para explicar el impacto local y global de cada parámetro.
- **Limitaciones:** sensible al sobreajuste si no se restringe la profundidad máxima de los árboles (`max_depth`) y la tasa de aprendizaje en conjuntos pequeños; requiere ajuste sistemático de múltiples hiperparámetros y, al igual que Random Forest, no extrapola fuera del dominio observado.

## 3. Síntesis Comparativa de los 10 Modelos

| Modelo | Categoría | Complejidad no lineal | Tamaño muestral mínimo sugerido | Interpretabilidad física | Extrapolación | Uso principal en microencapsulación de mandarina |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **RSM / Box-Behnken** | Estadístico (DoE) | Media (2.º orden) | $15\text{–}29$ | Alta | Baja | Optimización estructurada de $EE$, $R$ y $AA$ |
| **MLR** | Estadístico lineal | Nula | $8\text{–}15$ | Muy alta | Baja | Modelo base (*baseline*) y tamizaje inicial |
| **Modelos Logísticos** | Paramétrico acotado | Media (sigmoidal) | $12\text{–}25$ | Alta | Media-baja | Predicción acotada $(0\text{–}100\,\%)$ y clasificación de calidad |
| **Cinética 1.er Orden** | Fenomenológico | Media (exponencial) | $10\text{–}20$ | Muy alta | Alta (Arrhenius) | Degradación térmica de flavonoides y vida útil |
| **Difusión de Fick** | Fenomenológico | Alta (EDP/serie) | $10\text{–}20$ | Muy alta | Alta | Retención de D-limoneno y cinética de liberación |
| **PLSR** | Multivariado latente | Baja (lineal latente) | $15\text{–}30$ | Alta (VIP) | Baja | Datos colineales y acoplamiento con espectros FTIR |
| **SVR (RBF)** | Machine Learning | Alta | $15\text{–}50$ | Moderada | Baja | Predicción robusta en diseños experimentales pequeños |
| **ANN (MLP)** | Machine Learning | Muy alta | $25\text{–}80$ | Baja (SHAP) | Baja | Modelado multi-respuesta altamente no lineal |
| **Random Forest** | Ensamble ML | Alta | $30\text{–}100$ | Moderada | Nula | Datos heterogéneos con variables categóricas y ruido |
| **Gradient Boosting** | Ensamble ML | Muy alta | $30\text{–}100$ | Moderada (TreeSHAP) | Nula | Máxima precisión tabular en metaanálisis y planta piloto |

## 4. Criterios de Selección para las Fases 2 y 3 del Proyecto

- **En conjuntos experimentales reducidos ($n = 15\text{–}25$, diseño Box-Behnken puro):** combinar **RSM/Box-Behnken** (para interpretabilidad, ANOVA y deseabilidad) con **SVR** y **PLSR** (para verificación no paramétrica bajo validación cruzada LOOCV), manteniendo **MLR** como línea base de referencia.
- **En conjuntos ampliados o bases de datos integradas de literatura ($n \ge 40$):** priorizar **Gradient Boosting (XGBoost/LightGBM)**, **ANN (MLP regularizada)** y **Random Forest** para maximizar el desempeño predictivo en la aplicación de Streamlit, complementados con explicabilidad SHAP.
- **Para predicción mecanística de estabilidad y liberación:** acoplar la **Cinética de primer orden (Arrhenius)** y la **Difusión de Fick** como módulos complementarios de simulación de almacenamiento y liberación controlada.

## 5. Referencias Bibliográficas Recomendadas

- **Box, G. E. P., & Behnken, D. W.** (1960). Some new three level designs for the study of quantitative variables. *Technometrics*, 2(4), 455–475.
- **Breiman, L.** (2001). Random forests. *Machine Learning*, 45(1), 5–32.
- **Chen, T., & Guestrin, C.** (2016). XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 785–794.
- **Crank, J.** (1975). *The Mathematics of Diffusion* (2nd ed.). Oxford University Press.
- **Jafari, S. M., Assadpoor, E., He, Y., & Bhandari, B.** (2008). Encapsulation efficiency of food flavours and oils during spray drying. *Drying Technology*, 26(7), 816–835.
- **Keshani, S., Daud, W. R. W., Nourouzi, M. M., Namvar, F., & Ghasemi, M.** (2015). Spray drying: An overview on wall deposition, process and modeling. *Journal of Food Engineering*, 146, 152–162.
- **Smola, A. J., & Schölkopf, B.** (2004). A tutorial on support vector regression. *Statistics and Computing*, 14(3), 199–222.
- **Wold, S., Sjöström, M., & Eriksson, L.** (2001). PLS-regression: A basic tool of chemometrics. *Chemometrics and Intelligent Laboratory Systems*, 58(2), 109–130.

