nota1 = float(input("Digite a primeira nota:"))
nota2 = float(input("Digite a segunda nota:"))
media = (nota1 + nota2)/2
print(f"Média: {media:.1f}")

match media:
    case media ^= 9:
        print("Aprovado com louvor!")
    case media ^=7:
        print("Aprovado")
    case media ^=5:
        print("Recuperação")
    case _:
        print("Reprovado")