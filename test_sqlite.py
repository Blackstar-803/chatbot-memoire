import sqlite3

connexion = sqlite3.connect("test.db")
connexion.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, role TEXT, content TEXT)")
connexion.execute("INSERT INTO messages (role, content) VALUES (?, ?)", ("user", "Salut"))
connexion.commit()

for ligne in connexion.execute("SELECT * FROM messages"):
    print(ligne)

connexion.close()