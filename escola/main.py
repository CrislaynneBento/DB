from defs import cadastrar_aluno, listar_aluno, lancar_nota, ver_notas, calcular_media, remover_aluno
from banco import conexao

def menu():
    print("••••••• SISTEMA ESCOLAR ••••••••")
    print("1. Cadastrar Aluno")
    print("2. Listar Aluno")
    print("3. Lançar nota")
    print("4. Ver notas do Aluno")
    print("5. Calcular Média")
    print("6. Remover Aluno")
    print("0. Sair")
    print("••••••••••••••••••••••••••••••••")



while True:
    menu()
    opcao = input("\nDigite uma opção: ")

    if opcao == "0":
        conexao.close()
        print("Até logo")
        break
    elif opcao == "1":
        cadastrar_aluno()
    elif opcao == "2":
        listar_aluno()
    elif opcao == "3":
        lancar_nota()
    elif opcao == "4":
        ver_notas()
    elif opcao == "5":
        calcular_media()
    elif opcao == "6":
        remover_aluno()
    else:
        print("Opção inválida, tente novamente.")