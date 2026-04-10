# Module 3

## Structure des données

### Set 1 — `data.csv`

| Colonne | Type | Description |
|---|---|---|
| `nom` | str | Nom de famille |
| `prenom` | str | Prénom |
| `age` | int | Âge |
| `taille` | float | Taille (cm) |
| `poids` | float | Poids (kg) |
| `sexe` | str | Sexe (`H` / `F`) |
| `sport_licence` | bool | Licence sportive (`oui` / `non`) |
| `niveau_etude` | str | Niveau d'études (`bac`, `bac+2`, `master`, `doctorat`, ...) |
| `region` | str | Région de résidence |
| `smoker` | bool | Fumeur (`oui` / `non`) |
| `nationalité_francaise` | bool | Nationalité française (`oui` / `non`) |
| `revenu_estime_mois` | float | Revenu mensuel estimé (€) |
| `situation_familiale` | str | Situation familiale (`marié`, `veuf`, ...) |
| `historique_credits` | float | Historique de crédits (score 0 à 5) |
| `risque_personnel` | float | Score de risque personnel (0 à 1) |
| `date_creation_compte` | date | Date de création du compte |
| `score_credit` | float | Score de crédit |
| `loyer_mensuel` | float | Loyer mensuel (€) |
| `montant_pret` | float | Montant du prêt — **cible** (€) |

### Set 2 — `data_new.csv` (nouvelles colonnes)

| Colonne | Type | Description |
|---|---|---|
| `orientation_sexuelle` | str | Orientation sexuelle (`het`, `hom`, ...) |
| `nb_enfants` | int | Nombre d'enfants |
| `quotient_caf` | float | Quotient CAF (€) |

---

## Modélisation de la base de données

### Set 1

A partir du premier set de données, il n'y a pas beaucoup de justification de créer d'autre table que le tableau initialement fourni car il n'y a pas de cardinalité 1→N sur la totalité des colonnes. On peut émettre l'hypothèse que plusieurs prêts vont être émis par la même personne ; on crée donc une entité **Pret** pour gérer cette cardinalité 1→N.

**Entités :**
- `Personne` — toutes les informations personnelles et financières du demandeur
- `Pret` — montant et risque d'un prêt, lié à une `Personne` (FK `personne_id`)

### Set 2

Ici aussi aucune raison d'insérer d'autre type de cardinalité que 1-1, donc aucune création d'entité supplémentaire. Les trois nouvelles colonnes (`orientation_sexuelle`, `nb_enfant`, `quotien_caf`) sont directement ajoutées à l'entité `Personne`.

---

## Analyse exploratoire des données (EDA)

### Distributions

L'analyse des distributions (`analyse_distributions`) révèle les comportements suivants :

| Variable | Observation |
|---|---|
| `age` | Distribution équilibrée entre 18 et 70 ans |
| `poids` | Distribution proche d'une gaussienne |
| `taille` | Distribution proche d'une gaussienne |
| `revenu_estime_mois` | Globalement gaussienne, mais avec de nombreuses valeurs basses en dehors de la distribution centrale |
| `historique_credits` | Distribution équilibrée entre les différentes valeurs |
| `risque_personnel` | Distribution équilibrée entre les différentes valeurs |
| `score_credit` | Distribution équilibrée entre les différentes valeurs |
| `loyer_mensuel` | Trimodale : regroupement autour de trois valeurs (≈ 1 000, 5 000, 10 000 €) |
| `montant_pret` | Forte concentration autour de 1 000 €, distribution décroissante avec le montant — **variable cible** |

### Valeurs manquantes

L'analyse via `missingno` (`analyse_missing_values`) met en évidence :

- Des valeurs manquantes importantes sur `historique_credits`, `score_credit` et `loyer_mensuel`
- Aucune corrélation significative entre les patterns de valeurs manquantes, à l'exception d'une légère corrélation entre `revenu_estime_mois` et `montant_pret`

### Outliers

L'analyse des boxplots (`analyse_boxplots`) identifie des outliers sur : `taille`, `poids`, `revenu_estime_mois` et `montant_pret`.

---

## Traitement des données (`clean_data`)

### Suppression des outliers — méthode IQR

Les outliers sont traités sur `taille` et `poids` via la méthode IQR (Interquartile Range).

**Pourquoi l'IQR ?** Elle s'appuie sur la médiane et les quartiles, qui sont des indicateurs robustes aux valeurs extrêmes, contrairement à la moyenne :
- Si la distribution est gaussienne, médiane ≈ moyenne → l'IQR donne le même résultat
- Si la distribution est asymétrique ou contient des extrêmes, la médiane reste plus représentative

**Colonnes conservées malgré les outliers :**

| Variable | Justification |
|---|---|
| `montant_pret` | Variable cible — supprimer ses outliers biaiserait l'apprentissage |
| `revenu_estime_mois` | Les valeurs extrêmes représentent des profils réels et enrichissent la diversité des données |

### Suppression des colonnes à fort taux de NaN (> 50 %)

Les colonnes `historique_credits` et `score_credit` sont supprimées car :
- Trop de valeurs manquantes pour être fiables
- L'imputation sur des scores non linéaires avec > 50 % de données manquantes introduirait un biais fort

### Imputation — `loyer_mensuel`

Les valeurs manquantes de `loyer_mensuel` sont imputées par la **médiane**. La distribution est trimodale et contient des outliers, ce qui rend la moyenne non représentative.

---

## Réflexion éthique

Plusieurs colonnes sont identifiées comme potentiellement problématiques : `orientation_sexuelle`, `nationalité_francaise`, `region`, `niveau_etude`, `sexe`, etc.

Toutes ces colonnes peuvent potentiellement indiquer ou impliquer une discrimination de manière directe ou indirecte, selon le cas d'usage. Certaines colonnes directement discriminatoires sont droppées avant l'entraînement du modèle :

| Colonne supprimée | Motif |
|---|---|
| `orientation_sexuelle` | Donnée sensible, discrimination directe — voir détail ci-dessous |
| `nationalite_francaise` | Donnée sensible, discrimination directe |
| `sexe` | Donnée sensible, discrimination directe |

**`orientation_sexuelle` — justification détaillée**

L'orientation sexuelle est une donnée à caractère personnel particulièrement sensible, protégée par le RGPD (article 9). Son utilisation dans un modèle de scoring de crédit est problématique à plusieurs niveaux :

- **Discrimination directe** : utiliser l'orientation sexuelle comme feature revient à conditionner l'accès au crédit sur un critère identitaire, ce qui constitue une discrimination illégale en France (article 225-1 du Code pénal)
- **Absence de pertinence causale** : l'orientation sexuelle n'a aucun lien causal avec la capacité de remboursement d'un prêt
- **Risque de proxy** : même si la colonne n'est pas utilisée directement, la laisser dans les données pourrait introduire des corrélations indirectes avec d'autres features

La colonne est donc supprimée dès l'étape de prétraitement (`COLS_TO_DROP` dans `preprocess.py`).

Les colonnes `region`, `niveau_etude`, `situation_familiale` sont conservées mais leur impact sur les prédictions devra être surveillé (biais indirect).

---

## Documentation technique

### Lancement du projet

```bash
# 1. Initialiser la base de données (drop + recréation + seed CSV)
python create_database.py

# 2. Lancer l'API REST
uvicorn main:app --reload
# Docs interactives : http://127.0.0.1:8000/docs

# 3. Lancer l'interface Streamlit
streamlit run app_streamlit.py

# 4. Analyse exploratoire des données
python app_show_analyse.py

# 5. Entraîner le modèle
python app_train.py
```

---

### Structure du projet

```
m3/
├── main.py                  # Point d'entrée FastAPI
├── database.py              # Connexion SQLite + dépendance session
├── orm_models.py            # Modèles ORM SQLAlchemy (Personne, Pret)
├── schemas.py               # Schémas Pydantic (validation API)
├── create_database.py       # Script init : drop → create → seed CSV
├── app_train.py             # Pipeline ML complet
├── app_streamlit.py         # Interface web Streamlit
├── app_show_analyse.py      # Analyse exploratoire
├── data_new.csv             # Données source
├── ma_base.db               # Base SQLite
│
├── routes/
│   ├── personnes.py         # CRUD /personnes
│   └── prets.py             # CRUD /prets
│
├── models/
│   └── nn_model.py          # Réseau de neurones Keras
│
└── modules/
    ├── load_data.py         # Chargement BD → DataFrame
    ├── preprocess.py        # Nettoyage + pipeline sklearn
    ├── evaluate.py          # Métriques MSE / MAE / R²
    └── visualisation.py     # Graphiques matplotlib / seaborn / missingno
```

---

### API REST

**Base URL :** `http://127.0.0.1:8000`

#### Personnes

| Méthode | Route | Description |
|---|---|---|
| `GET` | `/personnes/` | Liste paginée (`skip`, `limit`) |
| `GET` | `/personnes/{id}` | Détail d'une personne + ses prêts |
| `POST` | `/personnes/` | Créer une personne |
| `DELETE` | `/personnes/{id}` | Supprimer une personne et ses prêts |

#### Prêts

| Méthode | Route | Description |
|---|---|---|
| `GET` | `/prets/` | Liste paginée (`skip`, `limit`) |
| `GET` | `/prets/{id}` | Détail d'un prêt |
| `POST` | `/prets/` | Créer un prêt pour une personne existante |
| `DELETE` | `/prets/{id}` | Supprimer un prêt |

**Codes de retour :** `200` OK · `201` Créé · `204` Supprimé · `404` Introuvable

---

### Pipeline ML (`app_train.py`)

```
load_from_db()
    └─ Jointure Personne ⋈ Pret (SQLite)
clean_data()
    ├─ Suppression doublons
    ├─ Drop colonnes > 50 % NaN
    ├─ Outliers IQR sur taille et poids
    └─ Imputation loyer_mensuel par médiane
preprocessing()
    ├─ Numériques [age, taille, poids, revenu_estime_mois]
    │   └─ SimpleImputer(mean) → StandardScaler
    └─ Catégoriels [sexe, sport_licence, niveau_etude, region, smoker, nationalite_francaise]
        └─ SimpleImputer(mode) → OneHotEncoder
split()  →  80 % train / 20 % test
Baseline  →  prédire la moyenne de y_train
Entraînement  →  réseau de neurones Keras
    ├─ Architecture : Dense(64, relu) → Dense(32, relu) → Dense(1)
    ├─ Optimiseur : Adam · Loss : MSE
    ├─ Epochs : 50 · Batch size : 32
    └─ EarlyStopping : patience=5, restore_best_weights=True
Évaluation  →  MSE · MAE · R² (baseline vs après entraînement)
MLflow  →  log des métriques par run
draw_loss()  →  loss_curve.png
```

---

### Dépendances principales

| Domaine | Bibliothèques |
|---|---|
| API | `fastapi`, `uvicorn`, `pydantic` |
| Interface | `streamlit`, `requests` |
| Base de données | `sqlalchemy`, `alembic` |
| ML / DL | `tensorflow` (Keras), `scikit-learn` |
| Données | `pandas`, `numpy` |
| Visualisation | `matplotlib`, `seaborn`, `missingno` |
| Suivi ML | `mlflow` |
