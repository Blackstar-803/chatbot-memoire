import json
import os
import sqlite3
from groq import Groq
print("Chargement en cours, patiente...")
from sentence_transformers import SentenceTransformer

client = Groq()
NOM_MODELE = "paraphrase-multilingual-MiniLM-L12-v2"
try:
    modele = SentenceTransformer(NOM_MODELE, local_files_only=True)  # copie déjà sur le PC
except Exception:
    modele = SentenceTransformer(NOM_MODELE)  # premier lancement : télécharger
FICHIER_FAITS = "faits.json"
MAX_MESSAGES = 10
MAX_FAITS = 2
SEUIL = 0.5

db = sqlite3.connect("memoire.db", check_same_thread=False)
db.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, role TEXT, content TEXT)")

def ajouter(role, content):
    db.execute("INSERT INTO messages (role, content) VALUES (?, ?)", (role, content))
    db.commit()

def derniers_messages(n):
    lignes = db.execute("SELECT role, content FROM messages ORDER BY id DESC LIMIT ?", (n,)).fetchall()
    return [{"role": role, "content": content} for role, content in reversed(lignes)]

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
    resultat = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[consigne] + historique,
    )
    return resultat.choices[0].message.content

if __name__ == "__main__":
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

        ajouter("user", texte)
        reponse = repondre(derniers_messages(MAX_MESSAGES), faits)
        print("Bot :", reponse)
        ajouter("assistant", reponse)

    db.close()