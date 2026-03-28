from banco import conexao, cursor

def cadastrar_aluno():
    nome = input("Nome: ")
    matricula = input("Matrícula: ")
    turma = input("Turma: ")

    cursor.execute("INSERT INTO alunos (nome, matricula, turma) VALUES(?, ?, ?)", 
                   (nome, matricula, turma))
    conexao.commit()
    print("Aluno cadastrado com sucesso! ✅")


def listar_aluno():
    cursor.execute("SELECT * FROM alunos")
    alunos = cursor.fetchall()

    if len(alunos) == 0:
        print("Sem alunos cadastrados.")
        return

    for aluno in alunos: 
        print("••••••••••••••••••••••••••••••••")
        print(f"Id: {aluno['id']}")
        print(f"Nome: {aluno['nome']}")
        print(f"Matricula: {aluno['matricula']}")
        print(f"Turma: {aluno['turma']}")
        print("••••••••••••••••••••••••••••••••")


def lancar_nota():
    listar_aluno()
    aluno_id = int(input("\n Digite o ID do aluno: "))

    cursor.execute("SELECT * FROM alunos WHERE id = ?", (aluno_id,))
    aluno = cursor.fetchone()

    if aluno is None:
        print("Aluno não encontrado.")
        return

    materia = input("Matéria: ")
    bimestre = input("Bimestre: ")
    nota = float(input("Nota: "))

    while nota < 0 or nota > 10:
        print("Nota inválida.")
        nota = float(input("Nota: "))

    cursor.execute("""
        INSERT INTO notas (aluno_id, materia, nota, bimestre) VALUES (?, ?, ?, ?)""",
        (aluno_id, materia, nota, bimestre))
    
    conexao.commit()
    print("Nota lançada com sucesso! ✅")

    
def ver_notas():
    listar_aluno()
    aluno_id = int(input("\n Digite o ID do aluno: "))

    cursor.execute("""
    SELECT alunos.nome, notas.materia, notas.nota, notas.bimestre
    FROM notas
    JOIN alunos ON notas.aluno_id = alunos.id
    WHERE alunos.id = ? 
    """, (aluno_id,))

    notas = cursor.fetchall()
    if len(notas) == 0:
        print("Nenhuma nota cadastrada.")
        return
    
    print("•••••••••••• NOTAS •••••••••••••")
    for nota in notas:
        print(f"Aluno: {nota['nome']}")
        print(f"Matéria: {nota['materia']}")
        print(f"Nota: {nota['nota']}")
        print(f"Bimestre: {nota['bimestre']}")
    print("••••••••••••••••••••••••••••••••")


def calcular_media():
    listar_aluno()
    aluno_id = int(input("Digite o ID do aluno: "))

    cursor.execute("SELECT * FROM alunos WHERE id = ?", (aluno_id,))
    aluno = cursor.fetchone()

    if aluno is None:
        print("Aluno não encontrado.")
        return
    
    cursor.execute ("SELECT AVG(nota) FROM notas WHERE aluno_id = ?", (aluno_id,))
    resultado = cursor.fetchone()
    media = resultado[0]

    if media is None:
        print("Esse aluno não tem notas cadastradas.")
        return
    
    print("•••••••••••• NOTAS •••••••••••••")
    print(f"Aluno: {aluno['nome']}")
    print(f"Turma: {aluno['turma']}")
    print(f"Média: {media:.1f}")
    

    if media >= 7:
        print("Situação: Aprovado!✅")
    else:
        print("Situação: Reprovado ❌")
    print("••••••••••••••••••••••••••••••••")


def remover_aluno():
    listar_aluno()
    aluno_id = int(input("\n Digite o ID do aluno: "))

    cursor.execute("SELECT * FROM alunos WHERE id =  ? ", (aluno_id,))
    aluno = cursor.fetchone()

    if aluno is None:
        print("Aluno não encontrado.")
        return
    
    cursor.execute("DELETE FROM notas WHERE aluno_id = ?", (aluno_id, ))
    cursor.execute("DELETE FROM alunos WHERE id = ?", (aluno_id, ))
    conexao.commit()
    print("Aluno removido com sucesso! ✅")

    
    
