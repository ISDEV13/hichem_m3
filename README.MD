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

## Réflexion éthique

Plusieurs colonnes sont identifiées comme potentiellement problématiques : `orientation_sexuelle`, `nationalité_francaise`, `region`, `niveau_etude`, `sexe`, etc.

Toutes ces colonnes peuvent potentiellement indiquer ou impliquer une discrimination de manière directe ou indirecte, selon le cas d'usage. Certaines colonnes directement discriminatoires sont droppées avant l'entraînement du modèle :

| Colonne supprimée | Motif |
|---|---|
| `orientation_sexuelle` | Donnée sensible, discrimination directe |
| `nationalite_francaise` | Donnée sensible, discrimination directe |
| `sexe` | Donnée sensible, discrimination directe |

Les colonnes `region`, `niveau_etude`, `situation_familiale` sont conservées mais leur impact sur les prédictions devra être surveillé (biais indirect).
