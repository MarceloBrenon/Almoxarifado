from datetime import datetime

def inicial():
    print("Menu do Estoque: \n"
        "1 - Adicionar\n"
        "2 - remover \n"
        "3 - historico \n"
        "4 - estoque \n"
        "5 - sair")
inicial()
historico_adicionado = []
historico_removido = []
estoque = {"PAPEL": 55, "CANETA" :100,"LAPIS":80, "TINTA" :5}
def menu():
    while True:
        try:
            escolha = int(input('>> '))
            if escolha < 1 or escolha > 5:
                print('Escolha uma opçao valida')
            else:
                return escolha
        except ValueError:
            print('Apenas numeros')




def adicionar():
    while True:
        try:
            responsavel = str(input('Nome do responsalvel: '))
            nome_produto = str(input('Nome do produto: ').strip().upper())
            quantidade = int(input('Quantidade: '))
            if nome_produto in estoque:
                estoque[nome_produto] += quantidade
                dia = datetime.now().strftime('%H:%M:%S')
                historico_adicionado.append(f'[{dia}] Nome do responsavel: {responsavel} | Produto: {nome_produto} | Quantidade adicionada: {quantidade}')
            else:
                estoque[nome_produto] = quantidade
                dia = datetime.now().strftime('%H:%M:%S')
                historico_adicionado.append(f'[{dia}] Nome do responsavel: {responsavel} | Produto: {nome_produto} | Quantidade adicionada: {quantidade}')
            return estoque
        except ValueError:
            print('Valor invalido')







def remover():
    while True:
        try:
            responsavel = str(input('Nome do responsalvel: '))
            nome_produto = str(input('Digite o nome do produto que sera removido: ').strip().upper())
            if nome_produto not in estoque:
                print('Produto nao encontrado')
            else:
                try:
                    quantidade = int(input('Quantidade a ser removida: '))
                    if quantidade > estoque[nome_produto]:
                        print('Quantidade invalida')
                    else:
                        estoque[nome_produto] -= quantidade
                        dia = datetime.now().strftime('%H:%M:%S')
                        historico_removido.append(f'[{dia}] Nome do responsavel: {responsavel} | Produto: {nome_produto} | Quantidade removida: {quantidade}')
                        if estoque[nome_produto] == 0:
                            del estoque[nome_produto]
                        return estoque
                except ValueError:
                    print("ERRO")
        except ValueError:
            print('ERRO')







while True:
    escolha = menu()

    match escolha:

        case 1:
            adicionar()
            inicial()
        case 2:
            remover()
            inicial()

        case 3:
            print('--- Historico de adicoes ---')
            for item in historico_adicionado:
                print(item)
            print('--- Historico de remocoes ---')
            for item in historico_removido:
                print(item)
            inicial()

        case 4:
            for produto, quantidade in estoque.items():
                print(f'-----------------\n'
                      f'Produto: {produto}\n'
                      f'Quantidade: {quantidade}\n'
                      f'-----------------')
            inicial()

        case 5:
            print('Encerrando...')
            break



