#1. Calcule a média de três notas
'''
nota1 = float(input"Informe a primeira nota:")
nota2 = float(input"Informe a segunda nota:")
nota3 = float(input"Informe a terceira nota:")
media = (nota1+nota2+nota3)/3
print(f"Media:{media:.1f}")
if media >=9:
    print("Aprovado com louvor!") 
elif media >7:
    print("Aprovado!")
else:
    print("Reprovado")
'''

#2.Entre com alguns dados de uma pessoa nome, email, peso e altura e imprima os dados em uma única linha.
nome = (input("Informe o nome da pessoa:"))
email = (input("E-mail:"))
peso = float(input("Peso:"))
altura = float(input("Altura:"))
print({"nome","email","peso","altura"})