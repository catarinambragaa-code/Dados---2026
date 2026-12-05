try:
    numeros = [20,40,19]
    print(numeros[0])
except IndexError:
    print("Tentativa de acesso a um índice fora da faixa de vetor!")
finally:
    print("Fecha os arquivos, encerrar conexão com o banco de dados")
print("Fim de programa!")