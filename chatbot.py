historique = []

def repondre(historique):
    # Faux modèle, qu'on remplacera par un vrai
    return f"J'ai {len(historique)} message(s) en mémoire."

while True:
    texte = input("Toi : ")

    # TODO 1 : quitter
    if texte == "quit":
        break

    # TODO 2 : mémoriser le message de l'utilisateur
    historique.append({"role": "user", "content": texte})

    reponse = repondre(historique)
    print("Bot :", reponse)

    # TODO 3 : mémoriser la réponse du bot
    historique.append({"role": "assistant", "content": reponse})