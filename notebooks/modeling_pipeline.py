from dataclasses import dataclass
import lightgbm as lgb
import numpy as np
import pandas as pd
from sklearn.metrics import (
    average_precision_score,
    f1_score,
    precision_score,
    recall_score,
)


@dataclass
class PipelineConfig:
    timestamp_col: str = "timestamp"
    station_col: str = "station_id"
    pollutant_col: str = "pm25"
    weather_cols: tuple[str, ...] = ("temperature", "humidity", "wind_speed", "wind_deg")
    hazard_threshold: float = 35.0
    baseline_threshold: float = 35.0
    horizon_hours: int = 3
    train_frac: float = 0.70
    val_frac: float = 0.15


def build_features(df: pd.DataFrame, cfg: PipelineConfig) -> tuple[pd.DataFrame, list[str]]:
    """Build leakage-free lag, weather, and cyclical time features per station."""
    data = df.copy()
    data[cfg.timestamp_col] = pd.to_datetime(data[cfg.timestamp_col])
    data = data.sort_values([cfg.station_col, cfg.timestamp_col]).reset_index(drop=True)

    grouped = data.groupby(cfg.station_col)[cfg.pollutant_col]
    future_val = grouped.shift(-cfg.horizon_hours)

    data["target_exceedance"] = (future_val >= cfg.hazard_threshold).astype(int)
    data["baseline_alert"] = (data[cfg.pollutant_col] >= cfg.baseline_threshold).astype(int)

    data = data[data[cfg.pollutant_col].notna() & future_val.notna()].copy()

    grouped_clean = data.groupby(cfg.station_col)[cfg.pollutant_col]
    for lag in (1, 2, 3, 6, 24):
        data[f"{cfg.pollutant_col}_lag_{lag}h"] = grouped_clean.shift(lag)

    data[f"{cfg.pollutant_col}_roll3_mean"] = (
        grouped_clean.rolling(3, min_periods=1).mean().reset_index(level=0, drop=True)
    )
    data[f"{cfg.pollutant_col}_diff_1h"] = (
        data[cfg.pollutant_col] - data[f"{cfg.pollutant_col}_lag_1h"]
    )

    hour = data[cfg.timestamp_col].dt.hour
    dow = data[cfg.timestamp_col].dt.dayofweek
    data["hour_sin"] = np.sin(2 * np.pi * hour / 24.0)
    data["hour_cos"] = np.cos(2 * np.pi * hour / 24.0)
    data["dow_sin"] = np.sin(2 * np.pi * dow / 7.0)
    data["dow_cos"] = np.cos(2 * np.pi * dow / 7.0)
    data["is_weekend"] = (dow >= 5).astype(int)

    if "wind_deg" in data.columns:
        rad = np.deg2rad(data["wind_deg"])
        data["wind_sin"] = np.sin(rad)
        data["wind_cos"] = np.cos(rad)

    if "station_type" in data.columns:
        data["station_type"] = data["station_type"].astype("category")

    weather_feats = [
        c for c in cfg.weather_cols if c != "wind_deg" and c in data.columns
    ]
    lag_feats = [
        c
        for c in data.columns
        if c.startswith(f"{cfg.pollutant_col}_lag_")
        or "_roll" in c
        or "_diff_" in c
    ]
    time_feats = ["hour_sin", "hour_cos", "dow_sin", "dow_cos", "is_weekend"]
    wind_feats = [c for c in ("wind_sin", "wind_cos") if c in data.columns]
    cat_feats = ["station_type"] if "station_type" in data.columns else []

    feature_cols = (
        [cfg.pollutant_col] + lag_feats + weather_feats + wind_feats + time_feats + cat_feats
    )
    return data, feature_cols


def split_chronologically(
    df: pd.DataFrame, cfg: PipelineConfig
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Split strictly in chronological order to avoid temporal leakage."""
    ordered = df.sort_values(cfg.timestamp_col).reset_index(drop=True)
    n = len(ordered)
    i_train = int(n * cfg.train_frac)
    i_val = int(n * (cfg.train_frac + cfg.val_frac))
    return ordered.iloc[:i_train], ordered.iloc[i_train:i_val], ordered.iloc[i_val:]


def find_best_threshold(y_true: np.ndarray, y_prob: np.ndarray) -> float:
    """Select probability threshold on validation predictions that maximizes F1."""
    best_t, best_score = 0.50, -1.0
    for t in np.linspace(0.10, 0.90, 81):
        preds = (y_prob >= t).astype(int)
        score = f1_score(y_true, preds, zero_division=0)
        if score > best_score:
            best_score = score
            best_t = float(t)
    return best_t


def summarize_predictions(
    name: str, y_true: np.ndarray, y_pred: np.ndarray, y_prob: np.ndarray | None = None
) -> dict:
    """Return standard classification and alert-rate summary metrics."""
    out = {
        "model": name,
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1": f1_score(y_true, y_pred, zero_division=0),
        "alert_rate": float(np.mean(y_pred)),
    }
    if y_prob is not None and len(np.unique(y_true)) > 1:
        out["pr_auc"] = average_precision_score(y_true, y_prob)
    else:
        out["pr_auc"] = np.nan
    return out


def fit_and_evaluate(df: pd.DataFrame, cfg: PipelineConfig) -> dict:
    """Train LightGBM with early stopping and compare against baseline rule."""
    featured, feature_cols = build_features(df, cfg)
    train_df, val_df, test_df = split_chronologically(featured, cfg)

    X_train, y_train = train_df[feature_cols], train_df["target_exceedance"].to_numpy()
    X_val, y_val = val_df[feature_cols], val_df["target_exceedance"].to_numpy()
    X_test, y_test = test_df[feature_cols], test_df["target_exceedance"].to_numpy()

    model = lgb.LGBMClassifier(
        n_estimators=500,
        learning_rate=0.03,
        num_leaves=31,
        random_state=42,
        verbose=-1,
    )
    model.fit(
        X_train,
        y_train,
        eval_set=[(X_val, y_val)],
        callbacks=[lgb.early_stopping(stopping_rounds=30, verbose=False)],
    )

    val_prob = model.predict_proba(X_val)[:, 1]
    best_t = find_best_threshold(y_val, val_prob)

    test_prob = model.predict_proba(X_test)[:, 1]
    test_pred = (test_prob >= best_t).astype(int)
    base_pred = test_df["baseline_alert"].to_numpy()

    metrics_df = pd.DataFrame([
        summarize_predictions(f"Baseline (>={cfg.baseline_threshold})", y_test, base_pred),
        summarize_predictions(f"LightGBM (t={best_t:.2f})", y_test, test_pred, test_prob),
    ])

    importances = pd.Series(
        model.feature_importances_, index=feature_cols
    ).sort_values(ascending=False)

    return {
        "tuned_threshold": best_t,
        "metrics": metrics_df,
        "importances": importances,
        "test_df": test_df.assign(pred_prob=test_prob, model_alert=test_pred),
    }