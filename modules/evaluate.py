# =============================================================================
#  ÉVALUATION DES PERFORMANCES DU MODÈLE
#  Calcule les métriques de régression standards : MSE, MAE et R².
# =============================================================================

from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


def evaluate_performance(y_true, y_pred) -> dict:
    """
    Calcule les métriques de régression entre les vraies valeurs et les prédictions.

    Args:
        y_true : valeurs réelles (array-like)
        y_pred : valeurs prédites (array-like)

    Returns:
        Dictionnaire {"MSE": ..., "MAE": ..., "R2": ...}
    """
    return {
        "MSE": mean_squared_error(y_true, y_pred),
        "MAE": mean_absolute_error(y_true, y_pred),
        "R2":  r2_score(y_true, y_pred),
    }
