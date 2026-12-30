from groq import Groq

client = Groq()  # lit la clé GROQ_API_KEY
historique = []

def repondre(historique):
    resultat = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=historique,  # TODO : qu'envoie-t-on au modèle ?
    )
    return resultat.choices[0].message.content

while True:
    texte = input("Toi : ")

    if texte == "quit":
        break

    historique.append({"role": "user", "content": texte})
    reponse = repondre(historique)
    print("Bot :", reponse)
    historique.append({"role": "assistant", "content": reponse})