import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.title("API Crédit — Interface")


page = st.sidebar.radio("Navigation", ["Personnes", "Prêts"])



if page == "Personnes":
    st.header("Personnes")

    # ── Lister ────────────────────────────────────────────────────────────────
    st.subheader("Lister")
    col1, col2 = st.columns(2)
    skip  = col1.number_input("Skip",  min_value=0, value=0, step=10)
    limit = col2.number_input("Limit", min_value=1, value=20, step=10)

    if st.button("Charger"):
        resp = requests.get(f"{API}/personnes/", params={"skip": skip, "limit": limit})
        if resp.ok:
            st.dataframe(resp.json())
        else:
            st.error(resp.text)

    st.divider()

    # ── Chercher par id ────────────────────────────────────────────────────────
    st.subheader("Chercher par id")
    pid = st.number_input("Id personne", min_value=1, step=1, key="pid_get")
    if st.button("Rechercher"):
        resp = requests.get(f"{API}/personnes/{pid}")
        if resp.ok:
            st.json(resp.json())
        else:
            st.error("Personne introuvable")

    st.divider()

    # ── Créer ──────────────────────────────────────────────────────────────────
    st.subheader("Créer une personne")
    with st.form("form_personne"):
        c1, c2 = st.columns(2)
        nom    = c1.text_input("Nom *")
        prenom = c2.text_input("Prénom *")

        c3, c4, c5 = st.columns(3)
        age    = c3.number_input("Âge", min_value=0, max_value=120, step=1)
        taille = c4.number_input("Taille (cm)", min_value=0.0, step=0.5)
        poids  = c5.number_input("Poids (kg)",  min_value=0.0, step=0.5)

        c6, c7 = st.columns(2)
        sexe   = c6.selectbox("Sexe", ["", "H", "F"])
        region = c7.text_input("Région")

        c8, c9 = st.columns(2)
        niveau_etude       = c8.selectbox("Niveau d'étude", ["", "bac", "bac+2", "bac+3", "master", "doctorat"])
        situation_familiale = c9.selectbox("Situation familiale", ["", "célibataire", "marié", "divorcé", "veuf"])

        c10, c11, c12 = st.columns(3)
        sport_licence         = c10.checkbox("Licence sportive")
        smoker                = c11.checkbox("Fumeur")
        nationalite_francaise = c12.checkbox("Nationalité française")

        c13, c14, c15 = st.columns(3)
        revenu       = c13.number_input("Revenu mensuel (€)", min_value=0.0, step=100.0)
        loyer        = c14.number_input("Loyer mensuel (€)",  min_value=0.0, step=50.0)
        score_credit = c15.number_input("Score crédit",       min_value=0.0, step=1.0)

        c16, c17 = st.columns(2)
        historique_credits = c16.number_input("Historique crédits (0 à 5)", min_value=0.0, max_value=5.0, step=0.1)
        nb_enfant          = c17.number_input("Nombre d'enfants", min_value=0, step=1)

        c18, c19, c20 = st.columns(3)
        orientation_sexuelle = c18.selectbox("Orientation sexuelle", ["", "hétérosexuel", "homosexuel", "bisexuel", "autre"])
        quotien_caf          = c19.text_input("Quotient CAF")
        date_creation_compte = c20.date_input("Date création compte", value=None)

        submitted = st.form_submit_button("Créer")

    if submitted:
        payload = {
            "nom": nom, "prenom": prenom,
            "age": age or None, "taille": taille or None, "poids": poids or None,
            "sexe": sexe or None, "region": region or None,
            "niveau_etude": niveau_etude or None,
            "situation_familiale": situation_familiale or None,
            "sport_licence": sport_licence, "smoker": smoker,
            "nationalite_francaise": nationalite_francaise,
            "revenu_estime_mois": revenu or None,
            "loyer_mensuel": loyer or None,
            "score_credit": score_credit or None,
            "historique_credits": historique_credits or None,
            "orientation_sexuelle": orientation_sexuelle or None,
            "nb_enfant": nb_enfant or None,
            "quotien_caf": quotien_caf or None,
            "date_creation_compte": str(date_creation_compte) if date_creation_compte else None,
        }
        resp = requests.post(f"{API}/personnes/", json=payload)
        if resp.ok:
            st.success(f"Personne créée avec l'id {resp.json()['id']}")
        else:
            st.error(resp.text)

    st.divider()

    # ── Supprimer ──────────────────────────────────────────────────────────────
    st.subheader("Supprimer une personne")
    pid_del = st.number_input("Id à supprimer", min_value=1, step=1, key="pid_del")
    if st.button("Supprimer", type="primary"):
        resp = requests.delete(f"{API}/personnes/{pid_del}")
        if resp.status_code == 204:
            st.success("Personne supprimée.")
        else:
            st.error("Personne introuvable")


# ══════════════════════════════════════════════════════════════════════════════
elif page == "Prêts":
    st.header("Prêts")

    # ── Lister ────────────────────────────────────────────────────────────────
    st.subheader("Lister")
    col1, col2 = st.columns(2)
    skip  = col1.number_input("Skip",  min_value=0, value=0, step=10, key="ps")
    limit = col2.number_input("Limit", min_value=1, value=20, step=10, key="pl")

    if st.button("Charger", key="load_prets"):
        resp = requests.get(f"{API}/prets/", params={"skip": skip, "limit": limit})
        if resp.ok:
            st.dataframe(resp.json())
        else:
            st.error(resp.text)

    st.divider()

    # ── Créer ──────────────────────────────────────────────────────────────────
    st.subheader("Créer un prêt")
    with st.form("form_pret"):
        personne_id = st.number_input("Id personne", min_value=1, step=1)
        montant     = st.number_input("Montant (€)", min_value=0.0, step=100.0)
        risque      = st.slider("Risque personnel (0 → 1)", 0.0, 1.0, step=0.01)
        submitted   = st.form_submit_button("Créer")

    if submitted:
        payload = {"personne_id": personne_id, "montant": montant, "risque_personnel": risque}
        resp = requests.post(f"{API}/prets/", json=payload)
        if resp.ok:
            st.success(f"Prêt créé avec l'id {resp.json()['id']}")
        else:
            st.error(resp.text)

    st.divider()

    # ── Supprimer ──────────────────────────────────────────────────────────────
    st.subheader("Supprimer un prêt")
    pret_del = st.number_input("Id prêt à supprimer", min_value=1, step=1)
    if st.button("Supprimer", type="primary", key="del_pret"):
        resp = requests.delete(f"{API}/prets/{pret_del}")
        if resp.status_code == 204:
            st.success("Prêt supprimé.")
        else:
            st.error("Prêt introuvable")
