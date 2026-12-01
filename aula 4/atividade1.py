nome = input("Nome do cliente:")
saldo = float(input("Digite o saldo do cliente:"))
saque = float(input("Digite o valor do saque:"))

if saque <=0:
    print("Valor do saque inválido!")
elif saque > saldo:
    print("Valor insuficiente para realizar o saque!")
else:
    #saldo = saldo - saque
    saldo -= saque
    print(f"Saque realizado com sucesso. \nSeu saldo atual é R${saldo:.2f}")