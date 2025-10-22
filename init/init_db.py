import sqlite3

# Abre (ou cria) o arquivo storage.db
conn = sqlite3.connect("storage.db")

# Lê o SQL do schema
with open("init/schema.sql", "r", encoding="utf-8") as f:
    schema = f.read()

# Executa o script SQL
conn.executescript(schema)
conn.commit()
conn.close()

print("✅ Banco de dados storage.db criado com sucesso!")
