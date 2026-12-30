from sentence_transformers import SentenceTransformer

modele = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

faits = ["J'aime le football", "J'aime le riz", "J'habite à Lomé"]
question = "Quel est mon sport préféré ?"

vecteurs_faits = modele.encode(faits)
vecteur_question = modele.encode(question)

print("Taille d'un vecteur :", len(vecteur_question))

scores = modele.similarity(vecteur_question, vecteurs_faits)[0]

for fait, score in zip(faits, scores):
    print(round(float(score), 2), fait)