#1.Leia um número e retorne como resposta se ele é positivo, negativo ou zero.
'''
numero = int(input("Informe um número:")) 
if numero>0:
    print("Positivo")
elif numero<0:
    print("Negativo")
else:
    print("Zero")
'''
'''
#2.Criar um algoritmo que receba quatro notas e calcule a média. Se a média for maior que 7 deverá ser exibida a mensagem aprovado
#caso contrário deverá ser exibida a mensagem reprovado.
nota1 = float(input("Primeira nota:"))
nota2 = float(input("Segunda nota:"))
nota3 = float(input("Terceira nota:"))
nota4 = float(input("Quarta nota:"))
media = (nota1+nota2+nota3+nota4)/4
print(f"Media:{media:.1f}")
if media >=7:
    print("Aprovado") 
else:
    print("Reprovado") 
    '''
'''
#3.Escreva um programa que encontre o valor máximo entre 2 números
numero1 = int(input("Digite um número:")) 
numero2 = int(input("Digite outro número:")) 
if numero1>numero2:
    print(f"O número {numero1} é maior do que o {numero2}")
elif numero1<numero2:
    print(f"O número {numero2} é maior do que o {numero1}")
else:
    print(f"Os números são iguais!")
'''

#4.Escreva um programa que funcione como uma calculadora simples de soma (+), subtração(-), multiplicação(*) e divisão(/)
numero1 = int(input("Digite um número:"))
sinal = input("Digite o sinal +, -, * ou /")
numero2 = int(input("Digite outro número:"))
match sinal: 
    case"+":
        print(f"{numero1} + {numero2} = {numero1+numero2}")
    case"-":
        print(f"{numero1} - {numero2} = {numero1-numero2}")
    case"*":
        print(f"{numero1} * {numero2} = {numero1*numero2}")
    case"/":
        print(f"{numero1} / {numero2} = {numero1//numero2}")
    case _:
        print("Operação inválida")