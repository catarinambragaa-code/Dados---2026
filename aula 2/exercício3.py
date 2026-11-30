horas_normais = float (input("Digite o número de horas trabalhadas no ano:"))
horas_extras = float (input("Digite o número de horas extras trabalhadas no ano:"))
salario = (horas_normais*10.00)+(horas_extras*15.00)
print(f"O salário da pessoa é {salario:.2f}")