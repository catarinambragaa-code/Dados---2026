numeros = [10,4, 9, 10, 5, 4, 30, 20]
nums = list(set(numeros))
print(nums)

cores = ["Verde", "Azul", "Amarelo", "Preto", "Branco"]
cores2 = ["Rosa", "Marrom", "Cinza", "Laranja"]
cores3 = cores2

print(id(cores))
print(id(cores))
print(id(cores3))