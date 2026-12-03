#1.Pedir o usuário para digitar um número e mostrar a tabuada desse número
'''
numero = int(input("Digite um número:"))

for i in range(1,11):
    print(f"{numero} x {i} = {numero*i}")
'''


#2.Leia a idade de uma determinada quantidade de pessoas que também deverá ser informada pelo usuário e diga no final quantos são de maior e menor idade.
'''
quantidade_pessoas = int(input("Quantidade de pessoas que deseja cadastrar: "))

menor_idade = 0
maior_idade = 0

for i in range(quantidade_pessoas): 
    idade = int(input("Digite a idade: "))
    if idade >=18:
        maior_idade = maior_idade + 1
    else:
        menor_idade = menor_idade + 1
print(f"Quantidade de maiores de idade: {maior_idade}")
print(f"Quantidade de menores de idade: {menor_idade}")
'''

#3.Fazer um algoritmo para que seja lida uma determinada quantidade de números. O usuário deverá ser perguntado se deseja continuar (S/s) caso outro caracter for digitado o programa será finalizado somando o total dos números digitados e exibindo a média.
'''
quantidade = 0
soma = 0 
resposta = "s"

while resposta == "s":
    numero = int(input("Digite um número: "))
    soma = soma + numero
    quantidade += 1 
    resposta = input("Deseja continuar? S/s").lower()
if quantidade>0:
    media = soma/quantidade
    print(f"soma dos números é igual a {soma}")
    print(f"soma dos números é igual a {media}")
else:
    print("Nenhum número foi digitado! ")
'''

#4.Peça ao usuário para digitar uma string e verifique se ela é um palíndromo (lê-se igual de trás para frente) usando for.
'''
texto = input("Digite um texto:")
texto_invertido=""
for caracter in texto:
    #print(caracter)
    texto_invertido = caracter + texto_invertido
if texto==texto_invertido:
    print("é um palíndromo!")
else:
    print("não é palíndromo!")
'''

#5. Peça uma palavra ao usuário e conte quantas vogais ela possui.
palavra = input("Digite uma palavra: ").lower()

quantidade = 0

for letra in palavra:
    if letra in "aeiouáàâãéêíóôõú":
        quantidade = quantidade + 1

print("Quantidade de vogais:", quantidade)