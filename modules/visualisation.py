# =============================================================================
#  VISUALISATION
#  Fonctions d'affichage console et de tracé matplotlib pour le suivi
#  des performances et de l'entraînement du modèle.
# =============================================================================

import matplotlib.pyplot as plt
import missingno as msno
import seaborn as sns
import pandas as pd


# ── Affichage console ─────────────────────────────────────────────────────────

def print_data(dico: dict, exp_name: str = "exp 1") -> None:
    print(f"{exp_name:=^60}")
    print(f"MSE: {dico['MSE']:.4f}   MAE: {dico['MAE']:.4f}   R²: {dico['R2']:.4f}")
    print("=" * 60)


# ── Courbes d'entraînement ────────────────────────────────────────────────────

def draw_loss(history, title: str = "Courbes de Loss et Val Loss",
              save_path: str = "loss_curve.png") -> None:
    plt.figure(figsize=(10, 6))
    plt.plot(history.history["loss"],     label="Loss (Entraînement)")
    plt.plot(history.history["val_loss"], label="Val Loss (Validation)", linestyle="--")
    plt.title(title)
    plt.xlabel("Époques")
    plt.ylabel("Loss (MSE)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    print(f"Courbe de loss sauvegardée → {save_path}")
    plt.show()


# ── Valeurs manquantes ────────────────────────────────────────────────────────

def analyse_missing_values(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    msno.matrix(df, ax=axes[0])
    axes[0].set_title("Matrice des valeurs manquantes")

    msno.bar(df, ax=axes[1])
    axes[1].set_title("Nombre de valeurs manquantes")

    msno.heatmap(df, ax=axes[2])
    axes[2].set_title("Corrélation des valeurs manquantes")

    plt.tight_layout()
    plt.show()


# ── Distributions ─────────────────────────────────────────────────────────────

def analyse_distributions(df: pd.DataFrame) -> None:
    colonnes = df.select_dtypes(include='number').columns

    fig, axes = plt.subplots(len(colonnes), 1, figsize=(8, 4 * len(colonnes)))

    if len(colonnes) == 1:
        axes = [axes]

    for ax, col in zip(axes, colonnes):
        sns.histplot(df[col], kde=True, ax=ax)
        ax.set_title(f"Distribution de {col}")

    plt.tight_layout()
    plt.show()


# ── Corrélations ──────────────────────────────────────────────────────────────

def analyse_correlations(df: pd.DataFrame) -> None:
    plt.figure(figsize=(10, 6))
    ax = sns.heatmap(df.select_dtypes(include='number').corr(), annot=True)
    ax.set_title("Matrice de corrélation")
    plt.tight_layout()
    plt.show()


# ── Outliers ──────────────────────────────────────────────────────────────────

def analyse_boxplots(df: pd.DataFrame) -> None:
    plt.figure(figsize=(10, 5))
    df.boxplot()
    plt.title("Boxplot global")
    plt.show()
