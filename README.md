# Chatbot avec mémoire

Chatbot en Python, dans le terminal, construit pour comprendre comment fonctionne la mémoire d'un assistant IA.

## Fonctionnalités

- Discussion avec un modèle de langage via l'API Groq (`openai/gpt-oss-20b`)
- Conversation sauvegardée dans une base SQLite et conservée après redémarrage
- Seuls les 10 derniers messages sont envoyés au modèle
- Commande `/retiens` pour enregistrer une information importante
- Recherche par le sens : au plus 2 faits sont envoyés, si leur score atteint 0,5 (embeddings et similarité cosinus)

## Installation

```bash
git clone https://github.com/Blackstar-803/chatbot-memoire.git
cd chatbot-memoire
pip install -r requirements.txt
```

La clé se crée sur console.groq.com. Au premier lancement, le modèle d'embeddings est téléchargé (environ 500 Mo).

## Utilisation

```
Toi : /retiens J'aime le football
Toi : Quel est mon sport préféré ?
Toi : quit
```

## Données

`memoire.db` et `faits.json` restent sur l'ordinateur et ne sont pas publiés. Les messages et les faits sélectionnés sont envoyés à Groq pour produire la réponse.

## Limites

- Le modèle peut donner des informations fausses ou dépassées.
- Les embeddings des faits sont recalculés à chaque question.

## Auteur

Oumarou Abdoul-Halime, étudiant en licence IA et Big Data à l'ESGIS-Togo.
## Interface web

Lancer avec : python -m streamlit run app.py

## Interface web

Lancer avec : python -m streamlit run app.py
