import streamlit as st
from chatbot import (charger, sauvegarder, ajouter, derniers_messages,
                     repondre, FICHIER_FAITS, MAX_MESSAGES)

st.title("Chatbot avec mémoire")
faits = charger(FICHIER_FAITS)

for message in derniers_messages(50):
    st.chat_message(message["role"]).write(message["content"])

texte = st.chat_input("Écris ton message")

if texte and texte.startswith("/retiens "):
    faits.append(texte.removeprefix("/retiens "))
    sauvegarder(FICHIER_FAITS, faits)
    st.success("C'est noté.")
elif texte:
    st.chat_message("user").write(texte)
    ajouter("user", texte)
    reponse = repondre(derniers_messages(MAX_MESSAGES), faits)
    ajouter("assistant", reponse)
    st.chat_message("assistant").write(reponse)