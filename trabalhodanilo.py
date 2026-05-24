import heapq

# Fila de prioridade
fila = []

# Controle de chegada
contador = 0


# =========================
# CADASTRAR PACIENTE
# =========================
def cadastrar_paciente():
    global contador

    nome = input("\nNome do paciente: ")

    print("\nNíveis de prioridade")
    print("1 - Básico")
    print("2 - Normal")
    print("3 - Alto")
    print("4 - Urgente")

    prioridade = int(input("Digite a prioridade: "))

    if prioridade < 1 or prioridade > 4:
        print("Prioridade inválida!\n")
        return

    # Inserção no heap
    heapq.heappush(fila, (-prioridade, contador, nome))

    contador += 1

    print(f"\nPaciente {nome} cadastrado com sucesso!\n")


# =========================
# TRADUZ PRIORIDADE
# =========================
def nome_prioridade(valor):

    if valor == 1:
        return "Básico"

    elif valor == 2:
        return "Normal"

    elif valor == 3:
        return "Alto"

    else:
        return "Urgente"


# =========================
# MOSTRAR FILA
# =========================
def mostrar_fila():

    if len(fila) == 0:
        print("\nFila vazia.\n")
        return

    print("\n===== FILA DE ESPERA =====")

    fila_ordenada = sorted(fila)

    for i, (prioridade, ordem, nome) in enumerate(fila_ordenada):

        prioridade_real = -prioridade

        print(
            f"{i + 1} - {nome} | Prioridade: {nome_prioridade(prioridade_real)}"
        )

    print()


# =========================
# ATENDER PACIENTE
# =========================
def atender_paciente():

    if len(fila) == 0:
        print("\nNenhum paciente na fila.\n")
        return

    print("\n===== PACIENTES PRIORITÁRIOS =====")

    # Ordena pela prioridade
    fila_ordenada = sorted(fila)

    for i, (prioridade, ordem, nome) in enumerate(fila_ordenada):

        prioridade_real = -prioridade

        print(
            f"{i + 1} - {nome} | Prioridade: {nome_prioridade(prioridade_real)}"
        )

    try:
        escolha = int(input("\nEscolha o número do paciente para atender: "))

        if escolha < 1 or escolha > len(fila_ordenada):
            print("Opção inválida!\n")
            return

        paciente_escolhido = fila_ordenada[escolha - 1]

        # Remove da fila original
        fila.remove(paciente_escolhido)

        # Reorganiza o heap
        heapq.heapify(fila)

        prioridade, ordem, nome = paciente_escolhido

        print("\n===== PACIENTE ATENDIDO =====")
        print(f"Nome: {nome}")
        print(f"Prioridade: {nome_prioridade(-prioridade)}\n")

    except ValueError:
        print("Digite apenas números!\n")


# =========================
# MENU PRINCIPAL
# =========================
while True:

    print("===== SISTEMA HOSPITALAR =====")
    print("1 - Cadastrar paciente")
    print("2 - Atender paciente")
    print("3 - Mostrar fila")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_paciente()

    elif opcao == "2":
        atender_paciente()

    elif opcao == "3":
        mostrar_fila()

    elif opcao == "4":
        print("\nSistema encerrado.")
        break

    else:
        print("\nOpção inválida!\n")