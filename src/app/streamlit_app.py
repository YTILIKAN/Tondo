"""Démo web Tondo — Streamlit."""

import streamlit as st

st.set_page_config(page_title="Tondo", page_icon="🌍")
st.title("Tondo — Traducteur pour langues africaines")
st.markdown("Choisis une paire de langues, tape un texte, traduis.")

source_lang = st.selectbox(
    "Langue source",
    ["Mooré", "Wolof", "Lingala", "Dioula", "Hausa", "Français"],
    disabled=True,
)
target_lang = st.selectbox(
    "Langue cible",
    ["Français", "Anglais", "Mooré", "Wolof", "Lingala"],
    disabled=True,
)

text = st.text_area("Texte à traduire", disabled=True)
st.button("Traduire", disabled=True)

st.caption("Démo en cours de développement.")
