def linhas( p = 40):
    print('=' * p)


def verificaridade(idade):
    while True:
        try:
            x = int(input(idade))
        except (ValueError, TypeError):
            print('Digite uma idade válida !')
        else:
            return x

def verificaremail(msg):
    email = input(msg)
    while True:
        if '@' not in email:
            print('Digite um email válido !')
        else:
            return email


def arquivoExiste(arq):
    try:
        a = open(arq, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True


def criarArquivo(arq):
    try:
        a = open(arq, 'wt+')
        a.close()
    except:
        print('\033[31mErro ao criar o arquivo.\033[m')
    else:
        print('Arquivo de texto criado com sucesso !')


def cadastrar(arq, nome, idade, email):
    try:
        a = open(arq, 'at')
    except:
        print('Erro ao abrir o arquivo.')
    else:
        try:
            a.write(f'{nome};{idade};{email}\n')
        except:
            print('Houve um erro na hora de escrever os dados')
        else:
            print(f'{nome} castrado(a) !')


def listarpessoas(arq):
    try:
        a = open(arq, 'rt')
    except:
        print('Erro ao abrir o arquivo.')
    else:
        linhas()
        for linha in a:
            dado = linha.split(';')
            dado[2] = dado[2].replace('\n', '')
            print(f'Nome: {dado[0]:>2}\nIdade: {dado[1]:>2} ano(s)\nEmail: {dado[2]:>2}')
            linhas()
    finally:
        a.close()


def buscarnome(arq, nome):
    try:
        a = open(arq, 'rt')
    except:
        print('Erro ao abrir o arquivo.')
    else:
            linhas()
            c = 0
            for linha in a:
                dado = linha.split(';')
                dado[2] = dado[2].replace('\n', '')
                if nome in linha:
                    c += 1
                    print(f'''    Nome:  {dado[0]} 
    Idade: {dado[1] } ano(s) 
    Email: {dado[2]}''')
            if c == 0:
                print('Nenhum usuário com esse nome encontrado !')

    finally:
        a.close()




