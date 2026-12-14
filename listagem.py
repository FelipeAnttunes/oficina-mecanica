def listar_clientes(clientes):
    print("\n      CLIENTES CADASTRADOS      ")

    if not clientes:
        print("Nenhum cliente cadastrado.")
        return

    for cliente in clientes:
        print(f"\nCódigo: {cliente['codigo']}")
        print(f"Nome: {cliente['nome']}")
        print(f"Telefone: {cliente['telefone']}")
        print(f"CPF: {cliente['cpf']}")


def listar_veiculos(veiculos, clientes):
    print("\n      VEÍCULOS CADASTRADOS      ")

    if not veiculos:
        print("Nenhum veículo cadastrado.")
        return

    for veiculo in veiculos:
        cliente = next(
            (
                cliente for cliente in clientes
                if cliente["codigo"] == veiculo["codigo_cliente"]
            ),
            None
        )
        nome_cliente = cliente["nome"] if cliente else "Cliente não encontrado"

        print(f"\nCódigo: {veiculo['codigo']}")
        print(f"Cliente responsável: {nome_cliente}")
        print(f"Marca: {veiculo['marca']}")
        print(f"Modelo: {veiculo['modelo']}")
        print(f"Ano: {veiculo['ano']}")
        print(f"Placa: {veiculo['placa']}")