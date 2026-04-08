from modules.preprocess import preprocessing, split
from modules.evaluate import evaluate_performance
from modules.load_data import load_from_db
from models.models import create_nn_model, train_model, model_predict
import mlflow
import matplotlib.pyplot as plt
from tensorflow.keras.callbacks import EarlyStopping

# ── Chargement des données ────────────────────────────────────────────────────
df = load_from_db()

# ── Prétraitement ─────────────────────────────────────────────────────────────
X, y, preprocessor = preprocessing(df)

# ── Split train / test ────────────────────────────────────────────────────────
X_train, X_test, y_train, y_test = split(X, y)

# ── Entraînement ──────────────────────────────────────────────────────────────
early_stop = EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)

model = create_nn_model(input_dim=X_train.shape[1])
model, history = train_model(
    model,
    X_train, y_train,
    X_val=X_test, y_val=y_test,
    epochs=50,
    callbacks=[early_stop]
)

# ── Évaluation ────────────────────────────────────────────────────────────────
with mlflow.start_run(run_name="entrainement"):
    y_pred_train = model_predict(model, X_train)
    perf_train = evaluate_performance(y_train, y_pred_train)

    y_pred_test = model_predict(model, X_test)
    perf_test = evaluate_performance(y_test, y_pred_test)

    mlflow.log_metrics({
        "mse_train": perf_train["MSE"],
        "mae_train": perf_train["MAE"],
        "r2_train":  perf_train["R2"],
        "mse_test":  perf_test["MSE"],
        "mae_test":  perf_test["MAE"],
        "r2_test":   perf_test["R2"],
    })

    print("Train :", perf_train)
    print("Test  :", perf_test)

# ── Courbes de loss ───────────────────────────────────────────────────────────
plt.plot(history.history['loss'], label='Train loss')
plt.plot(history.history['val_loss'], label='Val loss')
plt.title('Courbes de loss')
plt.xlabel('Époque')
plt.ylabel('MSE')
plt.legend()
plt.tight_layout()
plt.show()
