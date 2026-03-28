import sqlite3

conexao = sqlite3.connect("escola.db")
conexao.row_factory = sqlite3.Row
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS alunos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        matricula TEXT,
        turma TEXT
        )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS notas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        aluno_id INTEGER,
        materia TEXT,
        nota REAL,
        bimestre INTEGER,
        FOREIGN KEY (aluno_id) REFERENCES alunos(id))
""")

conexao.commit()