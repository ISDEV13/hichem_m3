# =============================================================================
#  PIPELINE D'ENTRAÎNEMENT DU MODÈLE
#  Lancement :  python app_train.py
#
#  Étapes :
#    1. Chargement des données depuis SQLite
#    2. Prétraitement (imputation, normalisation, encodage)
#    3. Split train / test
#    4. Entraînement du réseau de neurones
#    5. Évaluation et suivi MLflow
#    6. Tracé des courbes de loss
# =============================================================================

import numpy as np

from modules.load_data     import load_from_db
from modules.preprocess    import preprocessing, split, clean_data
from modules.evaluate      import evaluate_performance
from modules.visualisation import print_data, draw_loss
from models.nn_model       import create_nn_model, train_model, model_predict

import mlflow
from tensorflow.keras.callbacks import EarlyStopping


# ── 1. CHARGEMENT ─────────────────────────────────────────────────────────────

df = load_from_db()


# ── 2. NETTOYAGE ──────────────────────────────────────────────────────────────

df = clean_data(df)


# ── 3. PRÉTRAITEMENT ──────────────────────────────────────────────────────────

X, y, preprocessor = preprocessing(df)


# ── 3. SPLIT TRAIN / TEST ─────────────────────────────────────────────────────

X_train, X_test, y_train, y_test = split(X, y)


# ── 4. BASELINE (avant entraînement) ─────────────────────────────────────────
# Prédire la moyenne de y_train pour tout le monde = performance sans apprentissage.

baseline_pred_train = np.full_like(y_train, fill_value=y_train.mean(), dtype=float)
baseline_pred_test  = np.full_like(y_test,  fill_value=y_train.mean(), dtype=float)

perf_baseline_train = evaluate_performance(y_train, baseline_pred_train)
perf_baseline_test  = evaluate_performance(y_test,  baseline_pred_test)

print_data(perf_baseline_train, exp_name="Baseline — Train")
print_data(perf_baseline_test,  exp_name="Baseline — Test")


# ── 5. ENTRAÎNEMENT ───────────────────────────────────────────────────────────
# EarlyStopping arrête l'entraînement si val_loss ne s'améliore plus pendant
# 5 époques consécutives, et restaure les meilleurs poids automatiquement.

early_stop = EarlyStopping(
    monitor="val_loss",
    patience=5,
    restore_best_weights=True,
)

model = create_nn_model(input_dim=X_train.shape[1])

model, history = train_model(
    model,
    X_train, y_train,
    X_val=X_test, y_val=y_test,
    epochs=50,
    callbacks=[early_stop],
)


# ── 6. ÉVALUATION ET SUIVI MLFLOW ─────────────────────────────────────────────

with mlflow.start_run(run_name="entrainement"):

    y_pred_train = model_predict(model, X_train)
    y_pred_test  = model_predict(model, X_test)

    perf_train = evaluate_performance(y_train, y_pred_train)
    perf_test  = evaluate_performance(y_test,  y_pred_test)

    mlflow.log_metrics({
        # Baseline
        "baseline_mse_train": perf_baseline_train["MSE"],
        "baseline_mae_train": perf_baseline_train["MAE"],
        "baseline_r2_train":  perf_baseline_train["R2"],
        "baseline_mse_test":  perf_baseline_test["MSE"],
        "baseline_mae_test":  perf_baseline_test["MAE"],
        "baseline_r2_test":   perf_baseline_test["R2"],
        # Après entraînement
        "mse_train": perf_train["MSE"],
        "mae_train": perf_train["MAE"],
        "r2_train":  perf_train["R2"],
        "mse_test":  perf_test["MSE"],
        "mae_test":  perf_test["MAE"],
        "r2_test":   perf_test["R2"],
    })

    print_data(perf_train, exp_name="Après entraînement — Train")
    print_data(perf_test,  exp_name="Après entraînement — Test")


# ── 7. COURBES DE LOSS ────────────────────────────────────────────────────────

draw_loss(history)
