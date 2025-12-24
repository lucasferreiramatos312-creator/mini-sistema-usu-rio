# Função responsável por fazer o cadastro de um usuário
def fazer_cadastro():
    # Loop para garantir que o usuário digite a idade corretamente
    while True:
        # Solicita o nome do usuário, converte para minúsculo e remove espaços extras
        nome_usuario = input("Digite seu nome de usuário: ").lower().strip()
        try:
            # Solicita a idade e tenta converter para inteiro
            idade_usuario = int(input("Digite sua idade : "))

            # Cria um dicionário com os dados do usuário
            con_ent_dic = {
                "nome_de_usuario": nome_usuario,
                "idade_do_usuario": idade_usuario
            }

            # Adiciona o dicionário na lista de cadastros
            lista_cadastros.append(con_ent_dic)

            # Mensagem de sucesso
            print("Cadastro realizado com sucesso!")

            # Encerra o loop após cadastro válido
            break

        # Trata erro caso a idade não seja um número
        except ValueError:
            print("Erro: Digite a idade novamente exemplo: 24:")


# Função responsável por listar todos os usuários cadastrados
def listar_usuario():
    # Verifica se a lista está vazia
    if not lista_cadastros:
        print("Nenhum usuário cadastrado.")
        return

        # Percorre a lista de cadastros
    for pessoa in lista_cadastros:
        # Exibe o nome e a idade de cada usuário
        print(f" Nome do usuario  : {pessoa['nome_de_usuario']}, idade: {pessoa['idade_do_usuario']}")


# Função responsável por buscar um usuário pelo nome
def buscar_usuario():
    # Solicita o nome a ser buscado
    busca_de_nome = input("Digite o nome de usuário que deseja encontrar: ").lower().strip()

    # Variável de controle para saber se encontrou o usuário
    encontrado = False

    # Percorre a lista de cadastros
    for pessoa in lista_cadastros:
        # Compara o nome digitado com o nome armazenado
        if pessoa['nome_de_usuario'].lower() == busca_de_nome:
            # Exibe os dados do usuário encontrado
            print("Nome encontrado: ", pessoa['nome_de_usuario'], "Idade: ", pessoa['idade_do_usuario'])
            encontrado = True
            break

            # Caso não encontre nenhum usuário
    if not encontrado:
        print("Nome não encontrado!")


# Função responsável por remover um usuário pelo nome
def remover_usuario():
    # Solicita o nome do usuário que será removido
    remover = input("Digite o nome de usuário para ser removido: ").lower().strip()

    # Variável de controle para verificar se foi removido
    removido = False

    # Percorre a lista usando índice e valor
    for indice, pessoa in enumerate(lista_cadastros):
        # Verifica se o nome corresponde
        if pessoa['nome_de_usuario'].lower() == remover:
            # Remove o usuário da lista
            lista_cadastros.pop(indice)
            removido = True
            break

    # Caso o usuário não seja encontrado
    if not removido:
        print("Nome de usuário não encontrado!")
    else:
        # Mensagem de sucesso
        print("Usuário removido com sucesso!")


# Função responsável por exibir o menu e controlar o sistema
def menu():
    # Mensagem inicial
    print("Bem vindo! ")

    # Loop principal do sistema
    while True:
        print("O que deseja")

        # Exibe as opções do menu
        opcoes = input(
            "1: Fazer Cadastro\n"
            "2: Lista Usuários\n"
            "3: Buscar Usuário\n"
            "4: Remover Usuário\n"
            "5 : Sair\n"
            "Digite somente o número da opção desejada:\n")

        # Verifica a opção escolhida
        if opcoes == "1":
            fazer_cadastro()
        elif opcoes == "2":
            listar_usuario()
        elif opcoes == "3":
            buscar_usuario()
        elif opcoes == "4":
            remover_usuario()
        elif opcoes == "5":
            print("Saindo...!")
            break
        else:
            print("Opção invalida: Digite novamente o número da opção. ")