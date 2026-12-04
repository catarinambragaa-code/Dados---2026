paises = ["Brasil", "Estados Unidos", "China", "Chile", "Bolívia"]
pais = input("Insira o país que será removido da lista: ")

if pais in paises:
    paises.remove(pais)
else:
    print("País não encontrado!")
print(paises)
