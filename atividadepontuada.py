import os


class Reserva:
    def __init__(self, numero_aviao, nome_passageiro, assento):
        self.numero_aviao = numero_aviao
        self.nome_passageiro = nome_passageiro
        self.assento = assento

# Vetores globais
vetor_avioes = [0] * 4     
vetor_assentos = [0] * 4   
reservas_globais = []      

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def registrar_avioes():
    for i in range(4):
        vetor_avioes[i] = input(f"Informe o nome ou número do avião {i+1}: ").strip()
    print("Todos os aviões foram cadastrados com sucesso!")

def registrar_assentos():
    for i in range(4):
        vetor_assentos[i] = int(input(f"Quantos assentos disponíveis no avião {vetor_avioes[i]}: "))
    print("Assentos registrados com sucesso!")

def reservar_passagem():
    if len(reservas_globais) >= 20:
        print("Limite de 20 reservas globais atingido!")
        return
    
    num_aviao = input("Digite o número do avião para reservar: ").strip()
    if num_aviao in vetor_avioes:
        indice = vetor_avioes.index(num_aviao)
        
        
        assentos_ocupados = [r.assento for r in reservas_globais if r.numero_aviao == num_aviao]
        if len(assentos_ocupados) < vetor_assentos[indice]:
            assento_disponivel = 1
            while assento_disponivel in assentos_ocupados:
                assento_disponivel += 1
            
            nome_passageiro = input("Digite o nome do passageiro: ").strip()
            reservas_globais.append(Reserva(num_aviao, nome_passageiro, assento_disponivel))
            print(f"Reserva feita com sucesso para {nome_passageiro} no avião {num_aviao}, assento {assento_disponivel}!")
        else:
            print("Não há assentos disponíveis nesse avião.")
    else:
        print("Avião não encontrado.")

def consultar_por_aviao():
    num_aviao = input("Digite o nome ou número do avião para consultar: ").strip()
    if num_aviao in vetor_avioes:
        encontrou = False
        print(f"Lista de passageiros e assentos para o avião {num_aviao}:")
        for r in reservas_globais:
            if r.numero_aviao == num_aviao:
                print(f"- Passageiro: {r.nome_passageiro}, Assento: {r.assento}")
                encontrou = True
        if not encontrou:
            print("Nenhuma reserva encontrada para esse avião.")
    else:
        print("Avião não encontrado.")

def consultar_por_passageiro():
    nome_busca = input("Digite o nome do passageiro para consultar: ").strip().lower()
    encontrou = False
    print(f"Aviões ocupados pelo passageiro {nome_busca}:")
    for r in reservas_globais:
        if r.nome_passageiro.strip().lower() == nome_busca:
            print(f"- Avião: {r.numero_aviao}, Assento: {r.assento}")
            encontrou = True
    if not encontrou:
        print("Nenhuma reserva encontrada para esse passageiro.")


while True:
    print("\nMenu de Opções")
    print("1: Registrar número/nome dos aviões")
    print("2: Registrar assentos disponíveis")
    print("3: Reservar passagem aérea")
    print("4: Consultar por avião")
    print("5: Consultar por passageiro")
    print("6: Encerrar sistema")
    
    opcao = input("Escolha uma opção: ").strip()
    limpar_tela()
    
    if opcao == "1":
        registrar_avioes()
    elif opcao == "2":
        registrar_assentos()
    elif opcao == "3":
        reservar_passagem()
    elif opcao == "4":
        consultar_por_aviao()
    elif opcao == "5":
        consultar_por_passageiro()
    elif opcao == "6":
        print("Encerrando o sistema. Obrigado por usar!")
        break
    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")