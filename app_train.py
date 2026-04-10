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

from modules.load_data     import load_from_db
from modules.preprocess    import preprocessing, split
from modules.evaluate      import evaluate_performance
from modules.visualisation import print_data, draw_loss
from models.nn_model       import create_nn_model, train_model, model_predict

import mlflow
from tensorflow.keras.callbacks import EarlyStopping


# ── 1. CHARGEMENT ─────────────────────────────────────────────────────────────

df = load_from_db()


# ── 2. PRÉTRAITEMENT ──────────────────────────────────────────────────────────

X, y, preprocessor = preprocessing(df)


# ── 3. SPLIT TRAIN / TEST ─────────────────────────────────────────────────────

X_train, X_test, y_train, y_test = split(X, y)


# ── 4. ENTRAÎNEMENT ───────────────────────────────────────────────────────────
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


# ── 5. ÉVALUATION ET SUIVI MLFLOW ─────────────────────────────────────────────
# Les métriques sont loguées dans MLflow pour pouvoir comparer les runs.

with mlflow.start_run(run_name="entrainement"):

    # Prédictions sur train et test
    y_pred_train = model_predict(model, X_train)
    y_pred_test  = model_predict(model, X_test)

    # Calcul des métriques
    perf_train = evaluate_performance(y_train, y_pred_train)
    perf_test  = evaluate_performance(y_test,  y_pred_test)

    # Envoi vers MLflow
    mlflow.log_metrics({
        "mse_train": perf_train["MSE"],
        "mae_train": perf_train["MAE"],
        "r2_train":  perf_train["R2"],
        "mse_test":  perf_test["MSE"],
        "mae_test":  perf_test["MAE"],
        "r2_test":   perf_test["R2"],
    })

    # Affichage console
    print_data(perf_train, exp_name="Train")
    print_data(perf_test,  exp_name="Test")


# ── 6. COURBES DE LOSS ────────────────────────────────────────────────────────

draw_loss(history)
