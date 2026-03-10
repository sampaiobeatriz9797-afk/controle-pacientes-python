def mostrar_menu():
    print('\n=== Sistema de Controle de Pacientes ===')
    print('1 - Cadastrar paciente')
    print('2 - Listar pacientes')
    print('3 - Buscar paciente')
    print('4 - Remover paciente')
    print('5 - Sair')


def cadastrar_paciente(pacientes):
    nome = input('Digite o nome do paciente: ').strip()
    cpf = input('Digite o CPF do paciente: ').strip()

    paciente = {
        'nome': nome,
        'cpf': cpf
    }

    pacientes.append(paciente)
    print('\nPaciente cadastrado com sucesso!')


def listar_pacientes(pacientes):
    if len(pacientes) == 0:
        print('\nNenhum paciente cadastrado.')
    else:
        print('\n=== Lista de Pacientes ===')
        for paciente in pacientes:
            print(f"Nome: {paciente['nome']} | CPF: {paciente['cpf']}")


def buscar_paciente(pacientes):
    busca = input('Digite o nome do paciente: ').strip()
    encontrado = False

    if len(pacientes) == 0:
        print('\nNenhum paciente cadastrado.')
    else:
        for paciente in pacientes:
            if paciente['nome'].lower() == busca.lower():
                print(f"\nPaciente encontrado: {paciente['nome']} | CPF: {paciente['cpf']}")
                encontrado = True
                break

        if not encontrado:
            print('\nPaciente não encontrado.')


def remover_paciente(pacientes):
    remover_nome = input('Digite o nome do paciente para remover: ').strip()
    removido = False

    if len(pacientes) == 0:
        print('\nNenhum paciente cadastrado.')
    else:
        for i in range(len(pacientes)):
            if pacientes[i]['nome'].lower() == remover_nome.lower():
                pacientes.pop(i)
                print('\nPaciente removido com sucesso!')
                removido = True
                break

        if not removido:
            print('\nPaciente não encontrado para remoção.')


pacientes = []

while True:
    mostrar_menu()
    opcao = input('\nEscolha uma opção: ').strip()

    if opcao == '1':
        cadastrar_paciente(pacientes)

    elif opcao == '2':
        listar_pacientes(pacientes)

    elif opcao == '3':
        buscar_paciente(pacientes)

    elif opcao == '4':
        remover_paciente(pacientes)

    elif opcao == '5':
        print('\nEncerrando o sistema...')
        break

    else:
        print('\nOpção inválida. Tente novamente.')