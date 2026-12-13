# Fundamentos Técnico-Científicos de la Valorización Integral de la Mandarina (*Citrus reticulata*) y su Microencapsulación por Secado por Aspersión

![Mandarina (Citrus reticulata)](../img/mandarina_citrus.jpg)

## 1. Introducción y Contexto de Valorización Integral

La agroindustria citrícola genera entre un **40 % y un 60 % en masa** de subproductos sólidos (cáscara compuesta por flavedo y albedo, semillas y bagazo) respecto al fruto fresco procesado. En el caso de la mandarina (*Citrus reticulata* Blanco), estos residuos constituyen una fuente de alto valor agregado dentro de un esquema de **biorrefinería circular**, debido a su elevada concentración de metabolitos secundarios bioactivos:

- **Aceites esenciales (AE)** localizados principalmente en las glándulas oleíferas del **flavedo** (epicarpio coloreado): dominados por monoterpenos hidrocarbonados como el **D-limoneno** (65–90 %), $\gamma$-terpineno (5–20 %), $\alpha$-pineno, $\beta$-mirceno y compuestos oxigenados responsables del perfil aromático característico (linalool, decanal, $\alpha$-terpineol, timol y N-metilantranilato de metilo).
- **Flavonoides** concentrados en el **albedo** (mesocarpio esponjoso blanco) y el flavedo: principalmente **flavanonas glucosiladas** (hesperidina, narirutina, didimina) y **flavonas polimetoxiladas (PMFs)** exclusivas de cítricos (nobiletina, tangeretina, sinensetina), con reconocida actividad antioxidante, antiinflamatoria, cardioprotectora y antimicrobiana.

### 1.1 Limitaciones de los bioactivos libres y necesidad de microencapsulación

Tanto los aceites esenciales como los extractos ricos en flavonoides presentan restricciones tecnológicas críticas que limitan su incorporación directa en matrices alimentarias, nutracéuticas o cosméticas:

- **Alta volatilidad y oxidación del AE:** el D-limoneno y otros terpenos se volatilizan fácilmente y sufren autooxidación en presencia de oxígeno, luz y calor, formando hidroperóxidos, carvona y óxido de limoneno (notas sensoriales indeseables y pérdida de bioactividad).
- **Inestabilidad química y baja biodisponibilidad de flavonoides:** los polifenoles son susceptibles a la degradación térmica, fotoquímica y a cambios de pH; además, presentan baja solubilidad acuosa y sabor amargo o astringente.

La **microencapsulación mediante secado por aspersión (*spray drying*)** permite convertir emulsiones o dispersiones líquidas en polvos secos estables, protegiendo el núcleo bioactivo dentro de una matriz polimérica vítrea de **maltodextrina (MD)** y **goma arábiga (GA)**, facilitando su dosificación, almacenamiento y liberación controlada.

### 1.2 Esquema del proceso de valorización integral (biorrefinería secuencial)

```mermaid
flowchart TD
    A["Residuo de mandarina (Citrus reticulata)<br/>Flavedo + Albedo"] --> B["Acondicionamiento<br/>Lavado, reducción de tamaño"]
    B --> C["Extracción de Aceite Esencial (AE)<br/>Hidrodestilación / Arrastre con vapor /<br/>Prensado en frío / MAE"]
    C --> D["Fase 1: Aceite Esencial<br/>Rico en D-limoneno y terpenos"]
    C --> E["Residuo sólido desaceitado"]
    E --> F["Extracción de Flavonoides<br/>Sólido-líquido hidroalcohólica<br/>asistida por ultrasonido (UAE)"]
    F --> G["Fase 2: Extracto Rico en Flavonoides<br/>Hesperidina, narirutina, nobiletina, tangeretina"]
    D --> H["Formulación y Homogeneización<br/>Emulsión O/W con MD + GA<br/>(Ultra-Turrax / Alta presión)"]
    G --> H
    H --> I["Secado por Aspersión (Spray Drying)<br/>Atomización + Evaporación rápida"]
    I --> J["Microcápsulas en Polvo<br/>Estables, funcionales y estandarizadas"]
    J --> K["Caracterización, Modelado Predictivo<br/>y Validación Experimental"]
```

## 2. Fundamento Fisicoquímico de la Microencapsulación por Secado por Aspersión

El secado por aspersión es una operación unitaria continua que transforma una alimentación fluida (emulsión aceite-en-agua O/W o suspensión) en partículas sólidas micrométricas ($5\text{–}100\,\mu\text{m}$) en cuestión de segundos ($5\text{–}30\,\text{s}$).

### 2.1 Etapas fenomenológicas y transferencia de calor y masa

El proceso se rige por cuatro etapas acopladas:

- **Preparación de la emulsión o dispersión de alimentación:** el material de pared (MD y GA) se hidrata completamente en fase acuosa (o extracto acuoso concentrado de flavonoides libre de etanol residual), y el aceite esencial se incorpora mediante homogeneización de alto cizallamiento ($10\,000\text{–}24\,000\,\text{rpm}$) o microfluidización, buscando un tamaño medio de gota Sauter ($d_{3,2}$) inferior a $1\text{–}2\,\mu\text{m}$.
- **Atomización:** el fluido se dispersa en gotas finas ($10\text{–}200\,\mu\text{m}$) mediante boquilla de dos fluidos, boquilla de presión o disco rotatorio, incrementando exponencialmente el área interfacial de transferencia de calor y masa.
- **Deshidratación en contacto con aire caliente (flujo co-corriente):**
  - **Período de velocidad constante:** la superficie de la gota permanece saturada de agua; la evaporación ocurre a la temperatura de bulbo húmedo ($T_{bh}$), protegiendo los compuestos termolábiles pese a la alta temperatura del aire de entrada ($T_{\text{in}}$).
  - **Período de velocidad decreciente y formación de corteza (*crust*):** al descender la humedad superficial por debajo de un valor crítico, los polímeros de pared forman una película semipermeable.
- **Separación sólido-gas:** las microcápsulas secas se recuperan mediante un ciclón y un filtro de mangas.

### 2.2 Teoría de difusión selectiva y retención de volátiles

La retención de compuestos altamente volátiles como el D-limoneno (punto de ebullición aproximado de $176\,^\circ\text{C}$, con alta presión de vapor y volatilidad relativa en agua) se explica mediante la **Teoría de Difusión Selectiva** de Thijssen y Rulkens:

- Al disminuir el contenido de agua en la superficie de la gota durante el secado, el coeficiente de difusión del agua ($D_w$) decrece progresivamente, pero el coeficiente de difusión de las moléculas aromáticas más grandes ($D_a$) cae **varios órdenes de magnitud más rápido**.
- Cuando la relación $D_a / D_w \ll 1$, la capa externa de la gota actúa como una **membrana selectiva** que continúa permitiendo la salida del vapor de agua mientras bloquea la migración de los compuestos volátiles del aceite esencial.
- Por tanto, maximizar la retención de AE exige **formar la corteza lo más rápido posible** mediante una alta concentración de sólidos iniciales, un tamaño de gota de emulsión reducido y una $T_{\text{in}}$ adecuadamente elevada sin causar ruptura de la partícula (*ballooning*).

### 2.3 Transición vítrea ($T_g$) y fenómeno de pegajosidad (*stickiness*)

Los polvos obtenidos por secado por aspersión son predominantemente **amorfos**. Su estabilidad física depende de la temperatura de transición vítrea ($T_g$) de la matriz encapsulante. Si la temperatura del producto en la cámara ($T_{\text{out}}$) supera en más de $10\text{–}20\,^\circ\text{C}$ a la $T_g$ del sistema (estado gomoso o *rubbery state*), disminuye la viscosidad superficial, generando adhesión a las paredes de la cámara, aglomeración y colapso estructural.

El efecto plastificante del agua sobre la $T_g$ de la matriz polimérica se describe mediante la **ecuación de Gordon-Taylor**:

$$T_g = \frac{w_1 T_{g1} + k \, w_2 T_{g2}}{w_1 + k \, w_2}$$

donde $w_1$ y $w_2$ son las fracciones másicas del sólido polimérico y del agua ($T_{g2} \approx -135\,^\circ\text{C}$), respectivamente, y $k$ es una constante empírica relacionada con el cambio de capacidad calorífica ($\Delta C_{p2}/\Delta C_{p1}$).

### 2.4 Química y sinergia de los materiales de pared: Maltodextrina y Goma Arábiga

Ningún biopolímero individual cumple simultáneamente todos los requisitos ideales de encapsulación. La combinación **MD + GA** aprovecha propiedades complementarias:

| Propiedad | Maltodextrina (MD, DE 10–20) | Goma Arábiga (GA) | Sinergia MD + GA |
| :--- | :--- | :--- | :--- |
| **Naturaleza química** | Polisacárido hidrolizado del almidón (unidades de $\alpha$-D-glucosa con enlaces $\alpha$-1,4) | Heteropolisacárido ramificado (arabinogalactano) unido covalentemente a un 2 % aproximado de proteína | Matriz híbrida de alta densidad de empaquetamiento |
| **Capacidad emulsificante** | Muy baja o nula | Alta (la fracción proteica se adsorbe en la interfaz O/W; los polisacáridos aportan repulsión estérica) | Estabilidad coloidal prolongada sin surfactantes sintéticos |
| **Viscosidad en solución** | Baja, incluso al 30–40 % de sólidos | Alta a concentraciones mayores de 20–25 % | Permite elevar sólidos totales manteniendo atomización eficiente |
| **Temperatura de transición vítrea ($T_g$)** | Alta ($140\text{–}160\,^\circ\text{C}$ para DE 10 seco) | Moderada-alta ($120\text{–}135\,^\circ\text{C}$ seco) | Reduce pegajosidad y mejora el rendimiento en ciclón |
| **Retención de volátiles** | Moderada-baja cuando se usa sola | Excelente formadora de película | Alta eficiencia de encapsulación ($EE > 80\,\%$) |
| **Protección antioxidante y barrera al $\text{O}_2$** | Buena barrera contra oxígeno (especialmente DE 10–15) | Buena retención y matriz protectora | Minimiza la oxidación de D-limoneno y flavonoides |
| **Costo y disponibilidad** | Bajo y estable | Alto y sujeto a variabilidad de suministro | Optimización técnico-económica (típico 50:50 a 80:20 MD:GA) |

En la co-encapsulación de flavonoides, los grupos hidroxilo de las flavanonas (hesperidina, narirutina) y el carácter anfifílico de la fracción proteica de la GA junto con las cadenas helicoidales de la MD favorecen interacciones no covalentes (puentes de hidrógeno e interacciones hidrofóbicas), incrementando la solubilidad aparente y protegiendo los anillos fenólicos frente a la degradación térmica.

## 3. Variables de Proceso y Variables de Respuesta

### 3.1 Variables independientes críticas (proceso y formulación)

- **Temperatura del aire de entrada ($T_{\text{in}}$, rango típico: $130\text{–}190\,^\circ\text{C}$):**
  - Controla la tasa de evaporación, la humedad final del polvo y la temperatura de salida $T_{\text{out}}$ (generalmente $70\text{–}100\,^\circ\text{C}$).
  - Presenta un efecto dual: un incremento moderado acelera la formación de la corteza semipermeable, mejorando la $EE$ y el rendimiento al reducir la humedad y la pegajosidad; sin embargo, temperaturas excesivas ($> 180\text{–}190\,^\circ\text{C}$) provocan ebullición interna de la gota, fisuras en la cápsula (*cracking* o *ballooning*), volatilización del AE y degradación térmica de flavonoides.
- **Relación núcleo-encapsulante ($R_{N:E}$, rango típico: $1:4$ a $1:10$ p/p, equivalente a $10\text{–}25\,\%$ de carga de núcleo respecto a sólidos de pared):**
  - Determina el espesor efectivo de la matriz polimérica alrededor de las gotas de AE y las moléculas de flavonoides.
  - Cargas elevadas de núcleo ($> 20\text{–}25\,\%$) reducen la cobertura polimérica disponible, aumentan el tamaño de gota en la emulsión y elevan el aceite superficial no encapsulado, disminuyendo $EE$ y la estabilidad oxidativa.
- **Concentración de sólidos totales ($ST$, rango típico: $15\text{–}35\,\%$ p/p):**
  - Un mayor contenido de sólidos reduce la cantidad de agua a evaporar y acelera la formación de la película superficial, favoreciendo la difusión selectiva y el rendimiento.
  - Por encima del límite óptimo (usualmente $> 30\text{–}35\,\%$ según la proporción de GA), la viscosidad crece exponencialmente, dificultando la atomización y generando gotas más grandes, secado incompleto y deposición en las paredes de la cámara.
- **Variables operativas auxiliares (mantenidas constantes o incluidas como factores adicionales):**
  - Relación másica MD:GA (por ejemplo, $70:30$ o $60:40$ p/p).
  - Caudal de alimentación ($Q_f$, por ejemplo, $5\text{–}15\,\text{mL/min}$ a escala laboratorio).
  - Flujo o presión del aire de atomización y tasa de aspiración ($80\text{–}100\,\%$).

### 3.2 Variables de respuesta e indicadores de desempeño

#### Eficiencia de Encapsulación ($EE$, %)

Mide la fracción del compuesto bioactivo efectivamente retenida en el interior de la matriz respecto al contenido total presente en el polvo (o respecto a la carga teórica inicial):

- **Para aceite esencial ($EE_{\text{AE}}$):**

$$EE_{\text{AE}}\,(\%) = \frac{AE_{\text{total}} - AE_{\text{superficial}}}{AE_{\text{total}}} \times 100$$

donde $AE_{\text{total}}$ se determina mediante hidrodestilación tipo Clevenger o extracción asistida tras la ruptura completa de la cápsula en agua y solvente, y $AE_{\text{superficial}}$ mediante lavado suave con un solvente orgánico apolar (hexano o pentano) que no disuelve la pared de MD ni GA.

- **Para flavonoides o polifenoles totales ($EE_{\text{Flav}}$):**

$$EE_{\text{Flav}}\,(\%) = \frac{C_{\text{total}} - C_{\text{superficial}}}{C_{\text{total}}} \times 100$$

donde $C_{\text{total}}$ se cuantifica tras disolución completa de la microcápsula en mezcla agua:etanol o agua:metanol (por ejemplo, 50:50 v/v con sonicación) y $C_{\text{superficial}}$ mediante lavado rápido con etanol absoluto o metanol (donde MD y GA son insolubles).

#### Rendimiento del Proceso ($R$, %)

Cuantifica la eficiencia de recuperación másica de sólidos secos en el colector respecto a los sólidos totales alimentados:

$$R\,(\%) = \frac{m_{\text{polvo recolectado}} \cdot (1 - X_w)}{m_{\text{alimentación}} \cdot C_{ST}} \times 100$$

donde $X_w$ es la fracción másica de humedad del polvo y $C_{ST}$ es la fracción másica de sólidos totales en la emulsión de alimentación. En equipos de laboratorio (por ejemplo, Büchi B-290), rendimientos mayores o iguales a $50\text{–}70\,\%$ se consideran satisfactorios; a escala piloto o industrial se esperan valores superiores a $80\text{–}90\,\%$.

#### Actividad Antioxidante ($AA$) y Retención de Bioactividad

Se evalúa mediante ensayos complementarios de transferencia de electrones (SET) y transferencia de átomos de hidrógeno (HAT):

- **Capacidad de captación de radicales DPPH y ABTS:** expresada como equivalentes de Trolox ($\mu\text{mol TE/g}$ de polvo o de extracto) o porcentaje de inhibición:

$$\%\,\text{Inhibición} = \left( \frac{A_{\text{control}} - A_{\text{muestra}}}{A_{\text{control}}} \right) \times 100$$

- **Poder reductor férrico (FRAP):** expresado en $\mu\text{mol Fe}^{2+}/\text{g}$ o $\mu\text{mol TE/g}$.
- **Tasa de retención de actividad antioxidante ($R_{AA}$):**

$$R_{AA}\,(\%) = \frac{AA_{\text{microcápsula (base extracto)}}}{AA_{\text{emulsión/extracto inicial}}} \times 100$$

#### Parámetros fisicoquímicos complementarios de calidad

- **Humedad ($< 5\,\%$) y actividad de agua ($a_w < 0.30$):** garantizan estabilidad microbiológica y evitan la plastificación de la matriz.
- **Higroscopicidad** ($\text{g agua}/100\,\text{g sólidos}$ a $75\,\%$ HR) y **solubilidad en agua** ($> 85\text{–}95\,\%$).
- **Propiedades de flujo:** índice de Carr ($CI < 20\,\%$) y relación de Hausner ($HR < 1.25$).
- **Caracterización estructural:** morfología por microscopía electrónica de barrido (**SEM**), distribución de tamaño de partícula ($D_{4,3}$ y *Span*), interacciones moleculares por **FTIR-ATR** y transiciones térmicas por **DSC/TGA**.

### 3.3 Resumen de relaciones causa-efecto

| Variable de proceso | Rango típico | Efecto sobre $EE$ | Efecto sobre Rendimiento ($R$) | Efecto sobre Actividad Antioxidante ($AA$) |
| :--- | :---: | :--- | :--- | :--- |
| **$T_{\text{in}}$ ($^\circ\text{C}$)** | $130\text{–}190$ | Óptimo intermedio ($150\text{–}170\,^\circ\text{C}$); excesiva causa fisuras y volatilización | Aumenta hasta un máximo al reducir humedad y pegajosidad; muy alta puede degradar o caramelizar | Disminuye a temperaturas altas por degradación térmica de flavonoides y terpenos |
| **Relación núcleo:pared** | $1:4\text{ a }1:10$ | Disminuye al aumentar la proporción de núcleo por mayor aceite superficial | Disminuye con exceso de aceite porque la superficie oleosa se adhiere a la cámara | Aumenta la concentración absoluta por gramo de polvo, pero puede caer la retención porcentual |
| **Sólidos totales ($\%$ p/p)** | $15\text{–}35$ | Aumenta hasta 25–30 % por formación rápida de costra; cae si la viscosidad es excesiva | Aumenta por menor carga de agua; cae en viscosidades extremas por mala atomización | Efecto protector al acelerar el secado; neutral a moderadamente positivo en rango óptimo |

## 4. Modelos Matemáticos de Predicción y Optimización

Debido a las interacciones no lineales entre las variables térmicas, reológicas y de formulación en el secado por aspersión, el modelado cuantitativo combina diseños estadísticos clásicos con algoritmos de aprendizaje automático (*Machine Learning*).

### 4.1 Metodología de Superficie de Respuesta (RSM) con Diseño Box-Behnken (BBD)

El **diseño Box-Behnken (BBD)** es un diseño factorial incompleto, rotatorio o casi rotatorio, de tres niveles codificados ($-1, 0, +1$) especialmente idóneo para secado por aspersión porque **evita las combinaciones extremas simultáneas** (vértices del cubo experimental, donde todos los factores están en su nivel máximo o mínimo, lo que suele provocar fallos operativos o degradación severa).

#### Estructura para $k = 3$ factores ($x_1 = T_{\text{in}}$, $x_2 = R_{N:E}$, $x_3 = ST$)

- Número total de corridas experimentales:

$$N = 2k(k - 1) + n_c$$

- Para $k = 3$ y $n_c = 3\text{–}5$ réplicas en el punto central, se requieren únicamente **$15\text{–}17$ corridas experimentales** frente a las $27$ de un diseño factorial completo $3^3$.
- Codificación de variables:

$$x_i = \frac{X_i - X_{i,0}}{\Delta X_i}$$

donde $X_i$ es el valor real, $X_{i,0}$ el valor en el punto central y $\Delta X_i$ el paso de variación.

#### Modelo polinómico de segundo orden

Cada variable de respuesta ($Y \in \{EE_{\text{AE}}, EE_{\text{Flav}}, R, AA\}$) se aproxima mediante:

$$Y = \beta_0 + \sum_{i=1}^{k} \beta_i x_i + \sum_{i=1}^{k} \beta_{ii} x_i^2 + \sum_{i=1}^{k-1} \sum_{j=i+1}^{k} \beta_{ij} x_i x_j + \varepsilon$$

donde $\beta_0$ es el intercepto, $\beta_i$ los coeficientes lineales, $\beta_{ii}$ los cuadráticos (curvatura), $\beta_{ij}$ los de interacción doble y $\varepsilon$ el error aleatorio ($\varepsilon \sim \mathcal{N}(0, \sigma^2)$).

#### Evaluación estadística y optimización multi-respuesta

- **ANOVA:** significancia del modelo ($p < 0.05$), prueba de **falta de ajuste (*Lack of Fit*)** no significativa ($p > 0.05$), coeficiente de determinación $R^2$, $R^2_{\text{adj}}$, $R^2_{\text{pred}}$ (diferencia $R^2_{\text{adj}} - R^2_{\text{pred}} < 0.20$) y precisión adecuada (*Adeq Precision* $> 4$).
- **Función de Deseabilidad de Derringer y Suich:** permite optimizar simultáneamente múltiples respuestas en conflicto (por ejemplo, maximizar $EE$, $R$ y $AA$, y minimizar la humedad):

$$D = \left( d_1^{w_1} \cdot d_2^{w_2} \cdots d_m^{w_m} \right)^{\frac{1}{\sum_{r=1}^{m} w_r}}$$

donde cada deseabilidad individual $d_r \in [0, 1]$ se construye según el objetivo (maximizar, minimizar o valor objetivo) y $w_r$ representa la importancia relativa asignada.

### 4.2 Regresión Lineal Múltiple (MLR)

La **Regresión Lineal Múltiple** establece un modelo paramétrico lineal de primer orden (o lineal en los parámetros tras transformaciones) entre los predictores y cada respuesta:

$$\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}$$

El estimador por mínimos cuadrados ordinarios (OLS) viene dado por:

$$\hat{\boldsymbol{\beta}} = (\mathbf{X}^\top \mathbf{X})^{-1}\mathbf{X}^\top \mathbf{y}$$

#### Rol técnico, supuestos y limitaciones

- **Utilidad:** sirve como **modelo base (*baseline*)** de referencia para cuantificar la magnitud y dirección del efecto principal de cada variable, así como para estudios de tamizaje (*screening*) inicial o regiones operativas estrechas.
- **Verificación de supuestos:** linealidad, independencia de errores (Durbin-Watson cercano a $2$), homocedasticidad (Breusch-Pagan), normalidad de residuos (Shapiro-Wilk) y ausencia de multicolinealidad (Factor de Inflación de la Varianza, $\text{VIF} < 5$).
- **Limitación:** al omitir términos cuadráticos e interacciones complejas, suele presentar subajuste (*underfitting*) cuando el rango de $T_{\text{in}}$ o $ST$ abarca un punto óptimo interior con curvatura pronunciada.

### 4.3 Modelos de Aprendizaje Automático (*Machine Learning*)

Cuando se integran múltiples variables de proceso y de formulación (por ejemplo, relación MD:GA, tamaño de gota $d_{3,2}$, viscosidad, $T_{\text{in}}$, $Q_f$, $R_{N:E}$, $ST$) o se combinan datos de distintas campañas experimentales, los modelos de aprendizaje automático superan las restricciones de un polinomio fijo de segundo orden.

#### Algoritmos recomendados para ingeniería de procesos de secado

- **Redes Neuronales Artificiales (ANN – Perceptrón Multicapa, MLP):**
  - Arquitectura típica para conjuntos experimentales moderados: capa de entrada ($p$ variables normalizadas), una capa oculta con $h$ neuronas (activación `tanh` o `ReLU`) y capa de salida lineal.
  - Salida de la red:
    $$\hat{y} = \mathbf{W}^{(2)} \cdot \phi\!\left(\mathbf{W}^{(1)} \mathbf{x} + \mathbf{b}^{(1)}\right) + b^{(2)}$$
  - Requiere regularización estricta ($L_2$, *early stopping* o entrenamiento Levenberg-Marquardt con regularización bayesiana) para evitar sobreajuste.
- **Máquinas de Vectores de Soporte para Regresión (SVR) con kernel RBF:**
  - Minimiza el error fuera de un tubo de insensibilidad $\epsilon$, penalizando la complejidad mediante el hiperparámetro $C$ y controlando la flexibilidad no lineal con $\gamma$ en el kernel radial $K(\mathbf{x}, \mathbf{x}') = \exp(-\gamma \|\mathbf{x} - \mathbf{x}'\|^2)$. Es muy robusto en conjuntos de datos pequeños ($n = 15\text{–}60$).
- **Regresión con Procesos Gaussianos (GPR):**
  - Modelo probabilístico no paramétrico que predice tanto la media $\mu(\mathbf{x}^*)$ como la **incertidumbre predictiva** $\sigma(\mathbf{x}^*)$ en cualquier punto del espacio de diseño. Permite acoplar **optimización bayesiana** para sugerir el siguiente experimento más informativo.
- **Ensambles de Árboles (Random Forest y Gradient Boosting – XGBoost / LightGBM):**
  - Capturan interacciones de orden superior y permiten interpretar la relevancia de cada variable mediante valores **SHAP (*SHapley Additive exPlanations*)**. Resultan más efectivos cuando el número de observaciones supera las $40\text{–}50$ corridas.

#### Control de sobreajuste en datos experimentales pequeños

- Estandarización de entradas (Z-score o Min-Max) calculada **estrictamente dentro de cada pliegue** de entrenamiento para evitar fuga de datos (*data leakage*).
- Validación cruzada **Leave-One-Out (LOOCV)** o **$k$-fold repetida** (por ejemplo, $5$-fold $\times 10$ repeticiones) y búsqueda anidada de hiperparámetros (*nested CV*).

### 4.4 Comparativa de enfoques de modelado

| Criterio | Regresión Lineal Múltiple (MLR) | RSM (Box-Behnken) | Machine Learning (ANN / SVR / GPR / RF) |
| :--- | :--- | :--- | :--- |
| **Forma funcional** | Lineal rígida | Polinómica de segundo orden | No paramétrica y altamente flexible |
| **Tamaño de muestra típico** | Bajo ($n \ge 8\text{–}12$) | Bajo-moderado ($n = 15\text{–}29$) | Pequeño con SVR/GPR ($n \ge 15\text{–}30$); medio-alto con ANN/RF ($n \ge 40$) |
| **Captura de no linealidades** | No | Curvatura cuadrática e interacciones dobles | Sí, relaciones complejas y de orden superior |
| **Interpretabilidad física** | Muy alta (coeficientes directos) | Alta (ANOVA, superficies 3D, contornos) | Moderada (requiere análisis de sensibilidad o SHAP) |
| **Cuantificación de incertidumbre** | Intervalos de confianza y predicción analíticos | Intervalos analíticos y falta de ajuste | Nativa en GPR; mediante *bootstrapping* en otros algoritmos |
| **Rol recomendado** | Modelo base (*baseline*) y tamizaje | Optimización experimental estructurada | Predicción de alta precisión y escalado multivariado |

## 5. Protocolo de Validación Experimental y Predictiva

Un protocolo robusto garantiza tanto la **reproducibilidad fisicoquímica** del proceso como la **capacidad de generalización** de los modelos matemáticos.

### 5.1 Fase 1: Estandarización y caracterización de materia prima y extractos

- **Materia prima:** documentar variedad de *Citrus reticulata*, origen, estado de madurez, humedad inicial de la cáscara y relación másica flavedo/albedo.
- **Caracterización del aceite esencial:** rendimiento de extracción (% v/p o p/p), índice de refracción, densidad y perfil cromatográfico por **GC-MS** (cuantificación de D-limoneno, $\gamma$-terpineno, linalool y marcadores de oxidación).
- **Caracterización del extracto de flavonoides:** concentración de polifenoles totales (Folin-Ciocalteu, mg EAG/g), flavonoides totales ($\text{AlCl}_3$, mg EQ/g), cuantificación específica de hesperidina, narirutina, nobiletina y tangeretina por **HPLC-DAD**, y actividad antioxidante basal (DPPH, ABTS, FRAP).

### 5.2 Fase 2: Validación de la emulsión y ejecución del diseño experimental

- **Preparación estandarizada:** hidratar MD y GA en proporción definida durante $12\text{–}24\,\text{h}$ a temperatura controlada ($4\text{–}25\,^\circ\text{C}$) para asegurar disolución completa; incorporar el extracto de flavonoides y emulsionar el AE bajo condiciones fijas de homogeneización (tiempo, rpm y temperatura menor a $25\,^\circ\text{C}$ para evitar pérdidas previas).
- **Criterios de aceptación de la emulsión previa al secado:**
  - Tamaño de gota $d_{3,2} < 2.0\,\mu\text{m}$ (dispersión dinámica de luz o difracción láser).
  - Índice de cremado ($CI = 0\,\%$) durante al menos $2\text{–}4\,\text{h}$ (tiempo superior al de secado).
  - Viscosidad aparente compatible con el atomizador (típicamente $< 150\text{–}300\,\text{mPa}\cdot\text{s}$ a $25\,^\circ\text{C}$).
- **Ejecución del diseño Box-Behnken:**
  - **Aleatorización completa** del orden de las corridas para neutralizar derivas instrumentales o ambientales.
  - Inclusión de **$3\text{ a }5$ réplicas independientes en el punto central** para estimar el error puro experimental y evaluar la repetibilidad del equipo.
  - Registro continuo de variables de control: $T_{\text{in}}$, $T_{\text{out}}$, humedad relativa ambiental, caudal de alimentación y presión de atomización.

### 5.3 Fase 3: Validación analítica de las microcápsulas

Cada corrida experimental se evalúa por triplicado analítico ($n = 3$):

| Parámetro | Método analítico de referencia | Criterio de calidad u objetivo orientativo |
| :--- | :--- | :--- |
| **Eficiencia de encapsulación AE ($EE_{\text{AE}}$)** | Extracción total (Clevenger o solventes) frente a lavado superficial (hexano) con GC-FID/MS | $\ge 75\text{–}85\,\%$ |
| **Eficiencia de encapsulación Flavonoides ($EE_{\text{Flav}}$)** | Ruptura total (agua:etanol) frente a lavado superficial (etanol absoluto) con HPLC-DAD o UV-Vis | $\ge 80\text{–}90\,\%$ |
| **Rendimiento ($R$)** | Balance de masa en base seca | $\ge 55\text{–}70\,\%$ (escala laboratorio) |
| **Actividad antioxidante ($AA$)** | DPPH, ABTS y FRAP (curva de calibración con Trolox, $R^2 > 0.995$) | Retención $R_{AA} \ge 80\,\%$ |
| **Humedad y $a_w$** | Termobalanza o estufa al vacío ($70\,^\circ\text{C}$) e higrómetro de punto de rocío | Humedad $< 5\,\%$; $a_w < 0.30$ |
| **Morfología y estructura** | SEM (ausencia de grietas o poros), FTIR (integridad química), DSC ($T_g$) | Partículas esféricas sin fisuras; $T_g > 50\,^\circ\text{C}$ |

### 5.4 Fase 4: Validación estadística y confirmación experimental de los modelos

#### Métricas cuantitativas de comparación (MLR frente a RSM y ML)

Para cada modelo evaluado bajo validación cruzada y conjunto de prueba externo se calculan:

- **Coeficiente de determinación ($R^2$):**

$$R^2 = 1 - \frac{\sum_{i=1}^{n}(y_i - \hat{y}_i)^2}{\sum_{i=1}^{n}(y_i - \bar{y})^2}$$

- **Raíz del error cuadrático medio ($RMSE$):**

$$RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2}$$

- **Error absoluto medio ($MAE$) y Error porcentual absoluto medio ($MAPE$):**

$$MAE = \frac{1}{n}\sum_{i=1}^{n}|y_i - \hat{y}_i|, \qquad MAPE\,(\%) = \frac{100}{n}\sum_{i=1}^{n}\left|\frac{y_i - \hat{y}_i}{y_i}\right|$$

- **Relación de desempeño a desviación ($RPD = SD / RMSE$):** valores $RPD > 2.0$ indican buena capacidad predictiva; $RPD > 3.0$, capacidad excelente.

#### Pruebas confirmatorias en el punto óptimo

- Ejecutar **al menos 3 corridas experimentales independientes** bajo las condiciones óptimas predichas por la función de deseabilidad (RSM) y por el mejor modelo de ML.
- Verificar que los valores experimentales medios caigan dentro del **intervalo de predicción al 95 %** del modelo.
- Aplicar una **prueba $t$ de Student de una muestra** ($\alpha = 0.05$) comparando el valor experimental confirmado frente al valor predicho; la validación se considera exitosa si no existe diferencia estadísticamente significativa ($p > 0.05$) y el **error relativo absoluto es inferior al $5\text{–}10\,\%$**.
- Ejecutar **diagnóstico de residuos** (normalidad por Shapiro-Wilk, homocedasticidad por Breusch-Pagan, detección de puntos influyentes mediante distancia de Cook $D_i < 1$).

### 5.5 Fase 5: Validación de estabilidad acelerada y cinética de degradación

Para confirmar que las microcápsulas cumplen su función protectora durante el almacenamiento:

- **Diseño de almacenamiento:** almacenar microcápsulas óptimas y controles (AE libre y extracto de flavonoides sin encapsular) en viales ámbar cerrados a tres temperaturas (por ejemplo, $25\,^\circ\text{C}$, $35\,^\circ\text{C}$ y $45\,^\circ\text{C}$) y humedad relativa controlada ($33\,\%$ y $75\,\%$ HR) durante $30\text{–}90$ días.
- **Cinética de degradación de primer orden** para retención de D-limoneno, flavonoides y actividad antioxidante:

$$\ln\!\left(\frac{C_t}{C_0}\right) = -k \, t \qquad \text{con} \qquad t_{1/2} = \frac{\ln 2}{k}$$

donde $C_0$ es la concentración inicial, $C_t$ la concentración en el tiempo $t$, $k$ la constante de velocidad de degradación y $t_{1/2}$ el tiempo de vida media.

- **Dependencia térmica (ecuación de Arrhenius):**

$$\ln k = \ln A - \frac{E_a}{R_g \, T}$$

permitiendo estimar la energía de activación ($E_a$) y proyectar la vida útil en condiciones ambientales reales.

## 6. Referencias Bibliográficas Técnicas Recomendadas

- **Box, G. E. P., & Behnken, D. W.** (1960). Some new three level designs for the study of quantitative variables. *Technometrics*, 2(4), 455–475.
- **Derringer, G., & Suich, R.** (1980). Simultaneous optimization of several response variables. *Journal of Quality Technology*, 12(4), 214–219.
- **Gharsallaoui, A., Roudaut, G., Chambin, O., Voilley, A., & Saurel, R.** (2007). Applications of spray-drying in microencapsulation of food ingredients: An overview. *Food Research International*, 40(9), 1107–1121.
- **Jafari, S. M., Assadpoor, E., He, Y., & Bhandari, B.** (2008). Encapsulation efficiency of food flavours and oils during spray drying. *Drying Technology*, 26(7), 816–835.
- **Mahdavi, S. A., Jafari, S. M., Ghorbani, M., & Assadpoor, E.** (2014). Spray-drying microencapsulation of anthocyanins by natural biopolymers: A review. *Drying Technology*, 32(5), 509–518.
- **Montgomery, D. C.** (2017). *Design and Analysis of Experiments* (9th ed.). John Wiley & Sons.
- **Reineccius, G. A.** (2004). The spray drying of food flavors. *Drying Technology*, 22(6), 1289–1324.
- **Thijssen, H. A. C., & Rulkens, W. H.** (1968). Retention of aromas in drying food liquids. *De Ingenieur*, 80(47), 45–56.
- **Zema, D. A., Calabrò, P. S., Folino, A., Tamburino, V., Zappia, G., & Zimbone, S. M.** (2018). Valorisation of citrus processing waste: A review. *Waste Management*, 80, 252–273.
