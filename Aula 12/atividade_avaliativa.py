#=============================================================================================================================================
#                                              SISTEMA DE GERENCIAMENTO - HOSPITAL XPTO
#=============================================================================================================================================

#Criando os 20 quartos
def listar_quartos(quartos):
    for quarto in range(20):
        if quartos [quarto]:
            print(f"{quarto+1}.- {"Disponível"if quarto != None else "Ocupado"}")

#Pacientes internados

#Consultas

#Total de internações realizadas

#FUNÇÃO PARA CADASTRAR DOS DADOS DO PACIENTE
def cadastrar_paciente(tipo_atendimento):
    nome = input("nome do paciente: ")

    while nome =="":
        print("O nome não pode ficar vazio!")
        nome = input("Digite o nome novamente: ").strip()

    telefone = input("Digite o telefone: ").strip()
    paciente = {
        'nome':nome,
        'telefone':telefone
    }
    if tipo_atendimento =="consulta":
        especialidade = input("Especialidade da consulta: ").strip
        paciente["especialidade"] = especialidade

    elif tipo_atendimento =="internacao":
        data = input("Data da internação: ").strip
        paciente["data"] = data

    return paciente
        

#FUNÇÃO PARA VERIFICAR O NÚMERO DO QUARTO
def verificar_numero_quarto(numero):
    if numero.isdecimal():
        if numero >=1 and numero <= 20:
            return True

        else:
             return False
    else:
         return False


#FUNÇÃO PARA VERIFICAR SE O QUARTO ESTÁ OCUPADO
def verificar_quarto_ocupado(quartos, numero):
    if quartos[numero-1]!=None:
        return True
    else:
        return False

#FUNÇÃO DE INTERNAÇÃO
def internacao(quartos, paciente):
    disponivel = True
    for quarto in quartos:
        if quarto == None: 
            quarto = paciente
            print("Quarto reservado com sucesso!")
            break
        else: 
            disponivel = False
    if disponivel == False:
        print("Quarto ocupado!")


#FUNÇÃO PARA REALIZAR ALTA HOSPITALAR
def alta_hospitalar(quartos, pacientes):

    print("\n===== ALTA HOSPITALAR =====")

    numero = int(input("Digite o número do quarto (1 a 20): "))

    while numero < 1 or numero > 20:
        print("Número de quarto inválido!")
        numero = int(input("Digite o número do quarto (1 a 20): "))

    if quartos[numero - 1] == False:
        print("Esse quarto já está disponível!")
    else:
        quartos[numero - 1] = False

        for paciente in pacientes:
            if paciente["quarto"] == numero:
                pacientes.remove(paciente)
                break

        print("Alta hospitalar realizada com sucesso!")

#FUNÇÃO PARA LISTAR OS QUARTOS

#FUNÇÃO PARA CADASTRAR CONSULTA

#FUNÇÃO PARA MOSTRAR O FATURAMENTO

#MENU PRINCIPAL
def main():
    consultas = []
    internacao = [] 
    alta = []
    quartos = [None]*20
    pacientes = []
    total = 0
    
    while True:

        print('''
================================================
    HOSPITAL NÓS
================================================
1 - Consulta Ambulatorial
2 - Internação
3 - Alta Hospitalar
4 - Listar Quartos
5 - Faturamento
6 - Sair Programa
=================================================
''')
        opcao = int(input("Escolha uma opção: "))

        match opcao:

            case 1:
                consulta_ambulatorial(consultas)

            case 2:
                total_internacoes = internacao(
                    quartos, pacientes, total_internacoes
                )

            case 3:
                alta_hospitalar(quartos, pacientes)

            case 4:
                listar_quartos(quartos)

            case 5:
                faturamento(consultas, total_internacoes)

            case 6:
                print("Encerrando o programa...")
                break

            case _:
                print("Opção inválida!")


if __name__ == "__main__":
    main()
