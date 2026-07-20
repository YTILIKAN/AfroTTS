"""Démo web AfroTTS — Streamlit."""

import streamlit as st

st.set_page_config(page_title="AfroTTS", page_icon="🎙️")
st.title("AfroTTS — Synthèse vocale pour langues africaines")
st.markdown("Choisis une langue, tape un texte, écoute.")

language = st.selectbox(
    "Langue",
    ["Mooré", "Wolof", "Lingala", "Dioula", "Hausa"],
    disabled=True,
)

text = st.text_area("Texte à synthétiser", disabled=True)
st.button("Générer l'audio", disabled=True)

st.caption("Démo en cours de développement.")
