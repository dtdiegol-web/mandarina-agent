"""Módulo 4: Simulador de Machine Learning en vivo con datos experimentales o sintéticos."""

import numpy as np
import pandas as pd
import streamlit as st

try:
    from sklearn.cross_decomposition import PLSRegression as SklearnPLSRegression
    from sklearn.ensemble import RandomForestRegressor as SklearnRandomForestRegressor
    from sklearn.linear_model import Ridge as SklearnRidge
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
    from sklearn.model_selection import KFold, cross_val_score, train_test_split
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import StandardScaler

    SKLEARN_DISPONIBLE = True
    SKLEARN_ERROR = ""
except Exception as exc:  # pragma: no cover - respaldo ante políticas de DLL en Windows
    SKLEARN_DISPONIBLE = False
    SKLEARN_ERROR = str(exc)


# ---------------------------------------------------------------------------
# Implementaciones de respaldo en NumPy puro (equivalentes matemáticas exactas)
# ---------------------------------------------------------------------------

class _NodoArbol:
    __slots__ = ("feature", "threshold", "left", "right", "value")

    def __init__(self, feature=None, threshold=None, left=None, right=None, value=None):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.value = value


class _NumpyDecisionTreeRegressor:
    """Árbol CART de regresión con submuestreo de variables (para Random Forest)."""

    def __init__(self, max_depth: int = 8, min_samples_split: int = 4, max_features=None, rng=None):
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.max_features = max_features
        self.rng = rng or np.random.default_rng(42)
        self.root = None
        self.feature_importances_ = None

    def fit(self, x: np.ndarray, y: np.ndarray):
        n_samples, n_features = x.shape
        self.feature_importances_ = np.zeros(n_features, dtype=float)
        self.root = self._build(x, y, depth=0)
        total_imp = self.feature_importances_.sum()
        if total_imp > 0:
            self.feature_importances_ /= total_imp
        return self

    def _build(self, x: np.ndarray, y: np.ndarray, depth: int) -> _NodoArbol:
        n_samples, n_features = x.shape
        if depth >= self.max_depth or n_samples < self.min_samples_split or np.std(y) < 1e-10:
            return _NodoArbol(value=float(np.mean(y)))

        k_feats = n_features if self.max_features is None else max(1, min(n_features, self.max_features))
        feat_indices = self.rng.choice(n_features, size=k_feats, replace=False)

        parent_sse = float(np.sum((y - np.mean(y)) ** 2))
        best_gain = 0.0
        best_feat = None
        best_thresh = None
        best_left_mask = None

        for feat in feat_indices:
            vals = x[:, feat]
            uniq = np.unique(vals)
            if len(uniq) <= 1:
                continue
            if len(uniq) > 24:
                thresholds = np.quantile(uniq, np.linspace(0.08, 0.92, 20))
            else:
                thresholds = (uniq[:-1] + uniq[1:]) / 2.0

            for thresh in thresholds:
                left_mask = vals <= thresh
                n_left = int(np.sum(left_mask))
                n_right = n_samples - n_left
                if n_left < 2 or n_right < 2:
                    continue
                y_l = y[left_mask]
                y_r = y[~left_mask]
                sse = float(np.sum((y_l - np.mean(y_l)) ** 2) + np.sum((y_r - np.mean(y_r)) ** 2))
                gain = parent_sse - sse
                if gain > best_gain:
                    best_gain = gain
                    best_feat = int(feat)
                    best_thresh = float(thresh)
                    best_left_mask = left_mask

        if best_feat is None or best_left_mask is None:
            return _NodoArbol(value=float(np.mean(y)))

        self.feature_importances_[best_feat] += best_gain
        left = self._build(x[best_left_mask], y[best_left_mask], depth + 1)
        right = self._build(x[~best_left_mask], y[~best_left_mask], depth + 1)
        return _NodoArbol(feature=best_feat, threshold=best_thresh, left=left, right=right)

    def _predict_one(self, row: np.ndarray, node: _NodoArbol) -> float:
        while node.value is None:
            if row[node.feature] <= node.threshold:
                node = node.left
            else:
                node = node.right
        return node.value

    def predict(self, x: np.ndarray) -> np.ndarray:
        return np.array([self._predict_one(row, self.root) for row in x], dtype=float)


class _NumpyRandomForestRegressor:
    """Ensamble Random Forest de regresión en NumPy."""

    def __init__(self, n_estimators: int = 100, max_depth: int = 8, random_state: int = 42):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.random_state = random_state
        self.trees = []
        self.feature_importances_ = None

    def fit(self, x: np.ndarray, y: np.ndarray):
        x_arr = np.asarray(x, dtype=float)
        y_arr = np.asarray(y, dtype=float)
        n_samples, n_features = x_arr.shape
        rng = np.random.default_rng(self.random_state)
        max_feats = max(1, int(np.ceil(n_features * 0.7)))

        self.trees = []
        imps = np.zeros(n_features, dtype=float)
        for _ in range(self.n_estimators):
            idx = rng.integers(0, n_samples, size=n_samples)
            tree = _NumpyDecisionTreeRegressor(
                max_depth=self.max_depth,
                min_samples_split=4,
                max_features=max_feats,
                rng=rng,
            )
            tree.fit(x_arr[idx], y_arr[idx])
            self.trees.append(tree)
            imps += tree.feature_importances_

        self.feature_importances_ = imps / max(1, self.n_estimators)
        return self

    def predict(self, x: np.ndarray) -> np.ndarray:
        x_arr = np.asarray(x, dtype=float)
        preds = np.column_stack([tree.predict(x_arr) for tree in self.trees])
        return np.mean(preds, axis=1)


class _NumpyRidgeRegressor:
    """Regresión Ridge estandarizada en forma cerrada."""

    def __init__(self, alpha: float = 1.0):
        self.alpha = alpha
        self.mean_ = None
        self.std_ = None
        self.y_mean_ = 0.0
        self.coef_ = None

    def fit(self, x: np.ndarray, y: np.ndarray):
        x_arr = np.asarray(x, dtype=float)
        y_arr = np.asarray(y, dtype=float)
        self.mean_ = np.mean(x_arr, axis=0)
        self.std_ = np.where(np.std(x_arr, axis=0) > 1e-12, np.std(x_arr, axis=0), 1.0)
        xs = (x_arr - self.mean_) / self.std_
        self.y_mean_ = float(np.mean(y_arr))
        yc = y_arr - self.y_mean_
        n_features = xs.shape[1]
        a_mat = xs.T @ xs + self.alpha * np.eye(n_features)
        self.coef_ = np.linalg.solve(a_mat, xs.T @ yc)
        return self

    def predict(self, x: np.ndarray) -> np.ndarray:
        x_arr = np.asarray(x, dtype=float)
        xs = (x_arr - self.mean_) / self.std_
        return self.y_mean_ + xs @ self.coef_


class _NumpyPLSRegressor:
    """Regresión por Mínimos Cuadrados Parciales (algoritmo NIPALS)."""

    def __init__(self, n_components: int = 2):
        self.n_components = n_components
        self.mean_ = None
        self.std_ = None
        self.y_mean_ = 0.0
        self.coef_ = None

    def fit(self, x: np.ndarray, y: np.ndarray):
        x_arr = np.asarray(x, dtype=float)
        y_arr = np.asarray(y, dtype=float)
        self.mean_ = np.mean(x_arr, axis=0)
        self.std_ = np.where(np.std(x_arr, axis=0) > 1e-12, np.std(x_arr, axis=0), 1.0)
        xk = (x_arr - self.mean_) / self.std_
        self.y_mean_ = float(np.mean(y_arr))
        yk = (y_arr - self.y_mean_).copy()

        n_features = xk.shape[1]
        k = max(1, min(self.n_components, n_features, xk.shape[0] - 1))
        w_mat = np.zeros((n_features, k))
        p_mat = np.zeros((n_features, k))
        q_vec = np.zeros(k)

        for comp in range(k):
            w = xk.T @ yk
            norm_w = float(np.linalg.norm(w))
            if norm_w < 1e-12:
                break
            w /= norm_w
            t = xk @ w
            tt = float(t @ t)
            if tt < 1e-12:
                break
            p = (xk.T @ t) / tt
            q = float((yk @ t) / tt)
            xk = xk - np.outer(t, p)
            yk = yk - t * q
            w_mat[:, comp] = w
            p_mat[:, comp] = p
            q_vec[comp] = q

        r_mat = w_mat @ np.linalg.pinv(p_mat.T @ w_mat)
        self.coef_ = r_mat @ q_vec
        return self

    def predict(self, x: np.ndarray) -> np.ndarray:
        x_arr = np.asarray(x, dtype=float)
        xs = (x_arr - self.mean_) / self.std_
        return self.y_mean_ + xs @ self.coef_


def _r2_np(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    return 1.0 - ss_res / ss_tot if ss_tot > 1e-12 else 0.0


def _rmse_np(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(np.sqrt(np.mean((y_true - y_pred) ** 2)))


def _mae_np(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(np.mean(np.abs(y_true - y_pred)))


def _split_datos(x_df: pd.DataFrame, y: np.ndarray, test_size: float, seed: int = 42):
    if SKLEARN_DISPONIBLE:
        return train_test_split(x_df, y, test_size=test_size, random_state=seed)
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(x_df))
    n_test = max(2, int(round(len(x_df) * test_size)))
    test_idx = idx[:n_test]
    train_idx = idx[n_test:]
    return x_df.iloc[train_idx], x_df.iloc[test_idx], y[train_idx], y[test_idx]


# ---------------------------------------------------------------------------
# Dataset sintético y construcción de modelos
# ---------------------------------------------------------------------------

@st.cache_data
def generar_dataset_sintetico(n_corridas: int = 120, seed: int = 42) -> pd.DataFrame:
    """Genera un dataset sintético realista de 120 corridas de secado por aspersión."""
    rng = np.random.default_rng(seed)

    t_entrada = rng.uniform(130.0, 190.0, n_corridas)
    rel_ne = rng.uniform(0.10, 0.28, n_corridas)
    solidos = rng.uniform(15.0, 35.0, n_corridas)
    prop_ga = rng.uniform(0.0, 1.0, n_corridas)
    caudal = rng.uniform(5.0, 14.0, n_corridas)

    x1 = (t_entrada - 160.0) / 30.0
    x2 = (rel_ne - 0.16) / 0.08
    x3 = (solidos - 25.0) / 10.0
    x4 = prop_ga - 0.35

    ee = (
        87.2
        - 1.3 * x1
        - 5.1 * x2
        + 1.9 * x3
        + 3.2 * x4
        - 8.4 * (x1 ** 2)
        - 2.2 * (x2 ** 2)
        - 5.8 * (x3 ** 2)
        - 4.6 * (x4 ** 2)
        - 1.8 * x1 * x2
        + 1.5 * x1 * x3
        - 2.5 * x3 * np.maximum(0.0, x4)
        - 0.25 * (caudal - 9.0)
        + rng.normal(0.0, 1.65, n_corridas)
    )

    rendimiento = (
        72.4
        + 2.9 * x1
        - 3.6 * x2
        + 2.1 * x3
        - 4.2 * x4
        - 6.8 * (x1 ** 2)
        - 6.4 * (x3 ** 2)
        - 3.0 * np.maximum(0.0, x3) * np.maximum(0.0, x4)
        - 0.35 * (caudal - 9.0)
        + rng.normal(0.0, 1.85, n_corridas)
    )

    act_antiox = (
        88.0
        - 2.5 * x1
        - 2.1 * x2
        + 1.4 * x3
        - 1.1 * x4
        - 7.5 * (x1 ** 2)
        - 2.8 * (x3 ** 2)
        + rng.normal(0.0, 1.75, n_corridas)
    )

    humedad = (
        3.65
        - 0.041 * (t_entrada - 160.0)
        - 0.042 * (solidos - 25.0)
        + 0.45 * prop_ga
        + 0.06 * (caudal - 9.0)
        + rng.normal(0.0, 0.22, n_corridas)
    )

    return pd.DataFrame(
        {
            "temperatura_entrada_C": np.round(t_entrada, 2),
            "relacion_nucleo_encapsulante": np.round(rel_ne, 3),
            "solidos_totales_pct": np.round(solidos, 2),
            "proporcion_goma_arabiga": np.round(prop_ga, 2),
            "caudal_alimentacion_mL_min": np.round(caudal, 2),
            "eficiencia_encapsulacion_pct": np.round(np.clip(ee, 35.0, 97.5), 2),
            "rendimiento_secado_pct": np.round(np.clip(rendimiento, 30.0, 92.0), 2),
            "actividad_antioxidante_pct": np.round(np.clip(act_antiox, 40.0, 97.0), 2),
            "humedad_residual_pct": np.round(np.clip(humedad, 1.8, 7.2), 2),
        }
    )


def construir_modelo(nombre: str, params: dict):
    """Construye el modelo seleccionado (scikit-learn si está disponible; respaldo NumPy si no)."""
    if SKLEARN_DISPONIBLE:
        if nombre == "Random Forest":
            return SklearnRandomForestRegressor(
                n_estimators=params["n_estimators"],
                max_depth=params["max_depth"],
                random_state=42,
            )
        if nombre == "Ridge":
            return Pipeline(
                [
                    ("scaler", StandardScaler()),
                    ("model", SklearnRidge(alpha=params["alpha"], random_state=42)),
                ]
            )
        return Pipeline(
            [
                ("scaler", StandardScaler()),
                ("model", SklearnPLSRegression(n_components=params["n_components"])),
            ]
        )

    if nombre == "Random Forest":
        n_est = min(params["n_estimators"], 80)
        return _NumpyRandomForestRegressor(
            n_estimators=n_est,
            max_depth=params["max_depth"],
            random_state=42,
        )
    if nombre == "Ridge":
        return _NumpyRidgeRegressor(alpha=params["alpha"])
    return _NumpyPLSRegressor(n_components=params["n_components"])


def evaluar_cv_r2(nombre: str, params: dict, x_df: pd.DataFrame, y: np.ndarray, n_splits: int = 5) -> float:
    """Calcula el R² promedio en validación cruzada k-fold."""
    if SKLEARN_DISPONIBLE:
        cv = KFold(n_splits=n_splits, shuffle=True, random_state=42)
        scores = cross_val_score(construir_modelo(nombre, params), x_df, y, cv=cv, scoring="r2")
        return float(np.mean(scores))

    rng = np.random.default_rng(42)
    idx = rng.permutation(len(x_df))
    folds = np.array_split(idx, n_splits)
    x_arr = x_df.to_numpy(dtype=float)
    scores = []
    for i in range(n_splits):
        val_idx = folds[i]
        tr_idx = np.concatenate([folds[j] for j in range(n_splits) if j != i])
        m = construir_modelo(nombre, params)
        m.fit(x_arr[tr_idx], y[tr_idx])
        pred = np.asarray(m.predict(x_arr[val_idx])).ravel()
        scores.append(_r2_np(y[val_idx], pred))
    return float(np.mean(scores))


def obtener_importancias(modelo, nombre: str, columnas: list[str]) -> pd.DataFrame:
    """Extrae importancia de variables o magnitud de coeficientes estandarizados."""
    if nombre == "Random Forest":
        valores = modelo.feature_importances_
        etiqueta = "Importancia relativa"
    elif SKLEARN_DISPONIBLE:
        valores = np.abs(modelo.named_steps["model"].coef_).ravel()
        etiqueta = "Magnitud coeficiente |beta|"
    else:
        valores = np.abs(modelo.coef_).ravel()
        etiqueta = "Magnitud coeficiente |beta|"

    return (
        pd.DataFrame({"Variable": columnas, etiqueta: np.round(valores, 4)})
        .sort_values(etiqueta, ascending=False)
        .reset_index(drop=True)
    )


def render() -> None:
    """Renderiza el módulo de entrenamiento y evaluación de Machine Learning."""
    st.subheader("Simulador de Machine Learning con Datos Experimentales")
    st.write(
        "Cargue un archivo CSV con corridas experimentales de secado por aspersión o utilice "
        "el conjunto sintético de 120 corridas incorporado para entrenar y evaluar en vivo "
        "algoritmos de Random Forest, Ridge y PLSR."
    )

    if not SKLEARN_DISPONIBLE:
        st.caption(
            "Motor numérico activo: respaldo matemático exacto en NumPy (política de control de "
            "aplicaciones de Windows bloqueó una extensión binaria de scikit-learn)."
        )

    col_up, col_dl = st.columns([2.0, 1.0])
    with col_up:
        archivo = st.file_uploader(
            "Subir dataset experimental (formato CSV)",
            type=["csv"],
            help="Si no sube un archivo, se cargará automáticamente el dataset sintético de 120 corridas.",
        )

    df_sintetico = generar_dataset_sintetico(120, seed=42)
    with col_dl:
        st.markdown("##### Plantilla de datos")
        st.download_button(
            label="Descargar CSV sintético (120 corridas)",
            data=df_sintetico.to_csv(index=False).encode("utf-8"),
            file_name="dataset_microencapsulacion_120.csv",
            mime="text/csv",
        )

    if archivo is not None:
        try:
            df = pd.read_csv(archivo)
            st.success(f"Archivo cargado correctamente: {df.shape[0]} filas y {df.shape[1]} columnas.")
        except Exception as exc:
            st.error(f"No se pudo leer el archivo CSV: {exc}")
            return
    else:
        df = df_sintetico.copy()
        st.info("Usando el dataset sintético incorporado de 120 corridas de secado por aspersión.")

    with st.expander("Vista previa y resumen estadístico del dataset", expanded=False):
        st.dataframe(df.head(15), width="stretch", hide_index=True)
        st.dataframe(df.describe().round(3), width="stretch")

    cols_numericas = df.select_dtypes(include=[np.number]).columns.tolist()
    if len(cols_numericas) < 2:
        st.error("El dataset debe contener al menos 2 columnas numéricas (una respuesta y un predictor).")
        return

    st.markdown("#### Configuración del Experimento de Aprendizaje Automático")
    c_cfg1, c_cfg2, c_cfg3 = st.columns([1.1, 1.4, 1.0], gap="medium")

    with c_cfg1:
        default_target_idx = (
            cols_numericas.index("eficiencia_encapsulacion_pct")
            if "eficiencia_encapsulacion_pct" in cols_numericas
            else len(cols_numericas) - 1
        )
        objetivo = st.selectbox(
            "Variable objetivo (respuesta Y):",
            options=cols_numericas,
            index=default_target_idx,
        )

    predictores_disponibles = [c for c in df.columns if c != objetivo]
    default_preds = [
        c
        for c in [
            "temperatura_entrada_C",
            "relacion_nucleo_encapsulante",
            "solidos_totales_pct",
            "proporcion_goma_arabiga",
            "caudal_alimentacion_mL_min",
        ]
        if c in predictores_disponibles
    ]
    if not default_preds:
        default_preds = [c for c in cols_numericas if c != objetivo][: min(5, len(cols_numericas) - 1)]

    with c_cfg2:
        predictores = st.multiselect(
            "Variables predictoras (X):",
            options=predictores_disponibles,
            default=default_preds,
        )

    with c_cfg3:
        algoritmo = st.selectbox(
            "Algoritmo a entrenar:",
            options=["Random Forest", "Ridge", "PLSR"],
            index=0,
        )
        test_size = st.slider(
            "Proporción de validación (%)",
            min_value=15,
            max_value=40,
            value=20,
            step=5,
        ) / 100.0

    if not predictores:
        st.warning("Seleccione al menos una variable predictora para entrenar el modelo.")
        return

    df_modelo = df[predictores + [objetivo]].dropna()
    if len(df_modelo) < 10:
        st.error("Se requieren al menos 10 filas completas (sin valores nulos) para entrenar y validar.")
        return

    x_raw = pd.get_dummies(df_modelo[predictores], drop_first=True, dtype=float)
    y = df_modelo[objetivo].to_numpy(dtype=float)

    x_train, x_test, y_train, y_test = _split_datos(x_raw, y, test_size=test_size, seed=42)

    st.markdown("#### Hiperparámetros del Algoritmo")
    params: dict = {}
    if algoritmo == "Random Forest":
        hp1, hp2 = st.columns(2)
        params["n_estimators"] = hp1.slider("Número de árboles (n_estimators)", 25, 250, 75, 25)
        params["max_depth"] = hp2.slider("Profundidad máxima (max_depth)", 2, 16, 8, 1)
    elif algoritmo == "Ridge":
        params["alpha"] = st.slider("Regularización L2 (alpha)", 0.01, 50.0, 1.0, 0.1)
    else:
        max_comp = max(1, min(x_train.shape[1], x_train.shape[0] - 1))
        params["n_components"] = st.slider(
            "Número de componentes latentes (n_components)",
            min_value=1,
            max_value=max_comp,
            value=min(3, max_comp),
            step=1,
        )

    modelo = construir_modelo(algoritmo, params)
    modelo.fit(x_train, y_train)
    y_pred = np.asarray(modelo.predict(x_test)).ravel()

    if SKLEARN_DISPONIBLE:
        r2_val = float(r2_score(y_test, y_pred))
        rmse_val = float(np.sqrt(mean_squared_error(y_test, y_pred)))
        mae_val = float(mean_absolute_error(y_test, y_pred))
    else:
        r2_val = _r2_np(y_test, y_pred)
        rmse_val = _rmse_np(y_test, y_pred)
        mae_val = _mae_np(y_test, y_pred)

    n_splits = min(5, len(x_raw))
    r2_cv_mean = evaluar_cv_r2(algoritmo, params, x_raw, y, n_splits=n_splits)

    st.markdown("#### Métricas de Desempeño en Validación")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("R² en Validación", f"{r2_val:.4f}")
    k2.metric("RMSE en Validación", f"{rmse_val:.4f}")
    k3.metric("MAE en Validación", f"{mae_val:.4f}")
    k4.metric(f"R² Validación Cruzada ({n_splits}-fold)", f"{r2_cv_mean:.4f}")

    col_g1, col_g2 = st.columns([1.15, 1.0], gap="large")
    with col_g1:
        st.markdown("#### Observado frente a Predicho (Conjunto de Validación)")
        df_eval = pd.DataFrame(
            {
                "Valor Observado": y_test,
                "Valor Predicho": y_pred,
            }
        )
        st.scatter_chart(
            df_eval,
            x="Valor Observado",
            y="Valor Predicho",
            color="#006837",
        )

    with col_g2:
        st.markdown("#### Relevancia de Variables Predictoras")
        df_imp = obtener_importancias(modelo, algoritmo, x_raw.columns.tolist())
        st.bar_chart(df_imp.set_index("Variable"), color="#F2A900")

    st.markdown("#### Comparativa Rápida entre Random Forest, Ridge y PLSR")
    resumen = []
    comp_plsr = max(1, min(3, x_train.shape[1], x_train.shape[0] - 1))
    configs_bench = {
        "Random Forest": {"n_estimators": 60, "max_depth": 8},
        "Ridge": {"alpha": 1.0},
        "PLSR": {"n_components": comp_plsr},
    }
    for nombre_alg, cfg_alg in configs_bench.items():
        m_b = construir_modelo(nombre_alg, cfg_alg)
        m_b.fit(x_train, y_train)
        pred_b = np.asarray(m_b.predict(x_test)).ravel()
        resumen.append(
            {
                "Algoritmo": nombre_alg,
                "R² Validación": round(_r2_np(y_test, pred_b), 4),
                "RMSE Validación": round(_rmse_np(y_test, pred_b), 4),
                "MAE Validación": round(_mae_np(y_test, pred_b), 4),
            }
        )
    df_bench = pd.DataFrame(resumen).sort_values("R² Validación", ascending=False)
    st.dataframe(df_bench, width="stretch", hide_index=True)
