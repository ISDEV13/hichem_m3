# =============================================================================
#  MODÈLE DE RÉSEAU DE NEURONES
#  Création, entraînement et inférence du modèle Keras.
# =============================================================================

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense


# ── Création ──────────────────────────────────────────────────────────────────

def create_nn_model(input_dim):
    """
    Construit et compile un réseau de neurones dense à 2 couches cachées.

    Architecture :
        Dense(64, relu) → Dense(32, relu) → Dense(1)
    Optimiseur : Adam   |   Loss : MSE
    """
    model = Sequential([
        Dense(64, activation="relu", input_dim=input_dim),
        Dense(32, activation="relu"),
        Dense(1),
    ])
    model.compile(optimizer="adam", loss="mse")
    return model


# ── Entraînement ──────────────────────────────────────────────────────────────

def train_model(
    model,
    X, y,
    X_val=None, y_val=None,
    epochs=50,
    batch_size=32,
    verbose=0,
    callbacks=None,
):
    """
    Entraîne le modèle et retourne (model, history).

    Si X_val et y_val sont fournis, la validation est activée à chaque époque.
    """
    validation_data = (X_val, y_val) if X_val is not None and y_val is not None else None

    history = model.fit(
        X, y,
        validation_data=validation_data,
        epochs=epochs,
        batch_size=batch_size,
        verbose=verbose,
        callbacks=callbacks,
    )
    return model, history


# ── Prédiction ────────────────────────────────────────────────────────────────

def model_predict(model, X):
    """Retourne les prédictions aplaties en tableau 1-D."""
    return model.predict(X).flatten()
