def adicionar_produto():
    nome_produto = input('Digite o nome do produto que deseja cadastrar: ').strip()
    quantidade = input('Digite a quantidade em estoque: ').strip()

    with open('estoque.txt', 'a+', encoding='utf-8') as doc:
        doc.seek(0)
        linhas = doc.read().splitlines()

        for linha in linhas:
            nome, qtd = linha.split(',')

            if nome == nome_produto:
                print('Produto já cadastrado.')
                return

        doc.write(f'{nome_produto},{quantidade}\n')
        print('Produto adicionado com sucesso.')


def buscar_produto():
    nome_produto = input('Digite o nome do produto: ').strip()

    try:
        with open('estoque.txt', 'r', encoding='utf-8') as doc:

            for linha in doc:
                nome, quantidade = linha.strip().split(',')

                if nome == nome_produto:
                    print('\nProduto encontrado!')
                    print(f'Produto: {nome}')
                    print(f'Quantidade: {quantidade}')
                    return

            print('Produto não encontrado.')

    except FileNotFoundError:
        print('Estoque vazio.')


def atualizar_quantidade():
    nome_produto = input('Digite o nome do produto: ').strip()
    nova_quantidade = input('Digite a nova quantidade: ').strip()

    try:
        with open('estoque.txt', 'r', encoding='utf-8') as doc:
            linhas = doc.read().splitlines()

        encontrou = False

        for indice, linha in enumerate(linhas):
            nome, quantidade = linha.split(',')

            if nome == nome_produto:
                linhas[indice] = f'{nome},{nova_quantidade}'
                encontrou = True
                break

        if not encontrou:
            print('Produto não encontrado.')
            return

        with open('estoque.txt', 'w', encoding='utf-8') as doc:
            for linha in linhas:
                doc.write(linha + '\n')

        print('Quantidade atualizada com sucesso.')

    except FileNotFoundError:
        print('Estoque vazio.')


def remover_produto():
    nome_produto = input('Digite o nome do produto que deseja remover: ').strip()

    try:
        with open('estoque.txt', 'r', encoding='utf-8') as doc:
            linhas = doc.read().splitlines()

        novas_linhas = []
        encontrou = False

        for linha in linhas:
            nome, quantidade = linha.split(',')

            if nome == nome_produto:
                encontrou = True
            else:
                novas_linhas.append(linha)

        if not encontrou:
            print('Produto não encontrado.')
            return

        with open('estoque.txt', 'w', encoding='utf-8') as doc:
            for linha in novas_linhas:
                doc.write(linha + '\n')

        print('Produto removido com sucesso.')

    except FileNotFoundError:
        print('Estoque vazio.')


def listar_estoque():

    try:
        with open('estoque.txt', 'r', encoding='utf-8') as doc:
            linhas = doc.read().splitlines()

        if len(linhas) == 0:
            print('Estoque vazio.')
            return

        print('\n===== ESTOQUE =====')

        for linha in linhas:
            nome, quantidade = linha.split(',')
            print(f'Produto: {nome} | Quantidade: {quantidade}')

    except FileNotFoundError:
        print('Estoque vazio.')


def encerrar_programa():
    print('Programa encerrado.')


def menu():

    while True:

        print('\n===== MENU =====')
        print('1 - Adicionar produto')
        print('2 - Buscar produto')
        print('3 - Atualizar quantidade')
        print('4 - Remover produto')
        print('5 - Listar estoque')
        print('6 - Encerrar')

        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            adicionar_produto()

        elif opcao == '2':
            buscar_produto()

        elif opcao == '3':
            atualizar_quantidade()

        elif opcao == '4':
            remover_produto()

        elif opcao == '5':
            listar_estoque()

        elif opcao == '6':
            encerrar_programa()
            break

        else:
            print('Opção inválida.')


menu()