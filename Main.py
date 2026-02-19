from utilidades import *


arq = 'cadastros.txt'

if not arquivoExiste(arq):
    criarArquivo(arq)


while True:

    linhas()
    print('''    [1] Cadastrar nova pessoa
    [2] Listar pessoas cadastradas
    [3] Buscar por nome
    [4] Sair do programa''')
    linhas()

    try:
        resp = int(input('Escolha uma opção: '))
    except (ValueError, TypeError):
        print('Digite um número inteiro !')
    else:
        linhas()

        if resp == 1:
            nome = input('Nome: ')
            idade = verificaridade('Idade: ')
            email = verificaremail('Email: ')
            cadastrar(arq, nome, idade, email)

        elif resp == 2:
            listarpessoas(arq)

        elif resp == 3:
            nome = input('Digite o nome da pessoa: ')
            buscarnome(arq, nome)

        elif resp == 4:
            print('Encerrando o sistema...')
            break

        else:
            print('\033[31mDigite uma opção válida !\033[m')