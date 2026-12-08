#1.Analise a tupla
#numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
#Faça um programa que informe:
#Quantidade de elementos:
#Maior número:
#Menor número:
#Soma:
#Média:
#Quantidade de pares:
#Quantidade de ímpares:
#Quantidade de números maiores que 20:
#Quantidade de números menores que 10:
'''
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

quantidade_elementos = len(numeros)
maior = max(numeros)
menor = min(numeros)
total = sum(numeros)
media = total/quantidade_elementos

pares = 0
impares = 0

for numero in numeros:
    if numero %2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

quantidade_maior_20 = 0
quantidade_menor_10 = 0

for quantidade in numeros:
    if quantidade > 20:
        quantidade_maior_20 = quantidade_maior_20 + 1
    elif quantidade < 10:
        quantidade_menor_10 = quantidade_menor_10 + 1
print("Lista: ",numeros) 
print("Quantidade de elementos:",quantidade_elementos) 
print("Maior número:", maior)
print("Menor número:", menor)
print("Soma:", total)
print("Média:", media)
print("Quantidade de pares:", pares)
print("Quantidade de ímpares:", impares)
print("Quantidade de números maiores que 20:", quantidade_maior_20)
print("Quantidade de números menores que 10:", quantidade_menor_10)
'''

#2)Crie um programa em Python utilizando um dicionário abaixo para armazenar os livros, seus autores e os anos de publicação.

#biblioteca = {
#    "Use a Cabeça Java": {
#        "autor": "Kathy Sierra",
#        "ano": 2002,
#        "status": "Disponível"
#    },
#    "O Pequeno Príncipe": {
#        "autor": "Antoine de Saint-Exupéry",
#        "ano": 1943,
#        "status": "Disponível"
#    },
#    "A Culpa é das Estrelas": {
#        "autor": "John Green",
#        "ano": 2012,
#        "status": "Disponível"
#    },
#    "1984": {
#        "autor": "George Orwell",
#        "ano": 1949,
#        "status": "Disponível"
#    },
#    "Extraordinário": {
#        "autor": "R. J. Palacio",
#        "ano": 2012,
#        "status": "Disponível"
#    }
#}

#O programa deverá:

#Exibir todos os livros cadastrados e suas informações.
#Permitir pesquisar um livro pelo título.
#Permitir cadastrar um novo livro.
#Permitir alterar o autor de um livro cadastrado.
#Permitir excluir um livro do dicionário.
#Exibir a quantidade total de livros cadastrados.

biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}

while True:
    print("1-Exibir todos os livros")
    print("2-Pesquisar um livro pelo título")
    print("3-Cadastrar um novo livro")
    print("4-Alterar o autor de um livro cadastrado")
    print("5-Excluir um livro do dicionário")
    print("6-Exibir a quantidade total de livros cadastrados")
    print("7-Sair")

    opcao = input('Selecione a opção desejada: ')

    match opcao:
        case"1":
            for livros, informacoes in biblioteca.items():
                print(livros)
                print(informacoes["autor"])
                print(informacoes["ano"])
                print(informacoes["status"])
        case"2":
            livro = input("Digite o título do livro: ")
            if livro in biblioteca:
                print("Livro encontrado!")
                print(livro)
            else:
                print("Livro não encontrado")
        case"3":
            titulo = input("Digite o título do livro: ")
            if titulo in biblioteca:
                print("Livro já está cadastrado")
            else:
                autor = input("Digite o nome do autor: ")
                ano = input("Digite o ano do livro: ")
                biblioteca[titulo] = {
                    "autor":autor,
                    "ano": ano,
                    "status": "Disponivel"
                }
            print("Livro cadastrado com sucesso!")
        case"4":
            titulo = input("Digite o titulo do livro: ")
            if titulo in biblioteca:
                novo_autor = input("Digite o autor: ")
                biblioteca[titulo]["autor"] = novo_autor
                print("Sucesso")
            else:
                print("Livro não encontrado")
        case"5":
            titulo = input("Digite o titulo do livro: ")
            if titulo in biblioteca:
                del biblioteca[titulo]
                print("Sucesso")
            else:
                print("Livro não encontrado")
        case"6":
            print("Total", len(biblioteca))
        case"7":
            print("Encerrar cadastro!")
            break