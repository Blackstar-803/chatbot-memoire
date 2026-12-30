import json
import os
from groq import Groq

client = Groq()
FICHIER = "memoire.json"
FICHIER_FAITS = "faits.json"
MAX_MESSAGES = 10

def charger(fichier):
    if os.path.exists(fichier):
        with open(fichier, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def sauvegarder(fichier, donnees):
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)

def repondre(historique, faits):
    consigne = {"role": "system",
                "content": "Informations sur l'utilisateur : " + "; ".join(faits)}
    messages = [consigne] + historique[-MAX_MESSAGES:]
    resultat = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages  
    )
    return resultat.choices[0].message.content

historique = charger(FICHIER)
faits = charger(FICHIER_FAITS)

while True:
    texte = input("Toi : ")

    if texte == "quit":
        break

    if texte.startswith("/retiens "):
        faits.append(texte.removeprefix("/retiens "))
        sauvegarder(FICHIER_FAITS, faits)
        print("Bot : c'est noté.")
        continue

    historique.append({"role": "user", "content": texte})
    reponse = repondre(historique, faits)
    print("Bot :", reponse)
    historique.append({"role": "assistant", "content": reponse})
    sauvegarder(FICHIER, historique)