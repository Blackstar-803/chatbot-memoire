import json
import os
from groq import Groq

client = Groq()  # lit la clé GROQ_API_KEY
FICHIER = "memoire.json"
MAX_MESSAGES = 10

def charger():
    if os.path.exists(FICHIER):
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def sauvegarder(historique):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(historique, f, ensure_ascii=False, indent=2)

def repondre(historique):
    resultat = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=historique[-MAX_MESSAGES:],
    )
    return resultat.choices[0].message.content

historique = charger()   # TODO A

while True:
    texte = input("Toi : ")

    if texte == "quit":
        break

    historique.append({"role": "user", "content": texte})
    reponse = repondre(historique)
    print("Bot :", reponse)
    historique.append({"role": "assistant", "content": reponse})
    sauvegarder(historique)