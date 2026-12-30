import json
import os
from groq import Groq
from sentence_transformers import SentenceTransformer

client = Groq()
modele = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
FICHIER = "memoire.json"
FICHIER_FAITS = "faits.json"
MAX_MESSAGES = 10
MAX_FAITS = 2
SEUIL = 0.4

def charger(fichier):
    if os.path.exists(fichier):
        with open(fichier, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def sauvegarder(fichier, donnees):
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)

def faits_utiles(question, faits):
    if not faits:
        return []
    scores = modele.similarity(modele.encode(question), modele.encode(faits))[0]
    classement = sorted(zip(faits, scores), key=lambda paire: float(paire[1]), reverse=True)
    for fait, score in classement:
        print("  ", round(float(score), 2), fait)
    return [fait for fait, score in classement[:MAX_FAITS] if float(score) >= SEUIL]

def repondre(historique, faits):
    choisis = faits_utiles(historique[-1]["content"], faits)
    print("(faits envoyés :", choisis, ")")
    consigne = {"role": "system",
                "content": "Informations sur l'utilisateur : " + "; ".join(choisis)}
    messages = [consigne] + historique[-MAX_MESSAGES:]
    resultat = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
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