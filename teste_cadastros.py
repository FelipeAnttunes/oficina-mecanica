# from cadastros import (
#     cadastro_cliente,
#     cadastro_veiculo,
#     editar_cliente,
#     editar_veiculo
# )


# clientes = []
# veiculos = []


# def exibir_menu():
#     print("\n       TESTE DE CADASTROS       ")
#     print("1 - Cadastrar cliente")
#     print("2 - Cadastrar veículo")
#     print("3 - Editar cliente")
#     print("4 - Editar veículo")
#     print("5 - Listar clientes")
#     print("6 - Listar veículos")
#     print("0 - Sair")


# def listar_clientes():
#     print("\n      CLIENTES CADASTRADOS      ")

#     if not clientes:
#         print("Nenhum cliente cadastrado.")
#         return

#     for cliente in clientes:
#         print(f"\nCódigo: {cliente['codigo']}")
#         print(f"Nome: {cliente['nome']}")
#         print(f"Telefone: {cliente['telefone']}")
#         print(f"CPF: {cliente['cpf']}")


# def listar_veiculos():
#     print("\n      VEÍCULOS CADASTRADOS      ")

#     if not veiculos:
#         print("Nenhum veículo cadastrado.")
#         return

#     for veiculo in veiculos:
#         cliente = next(
#             (
#                 cliente for cliente in clientes
#                 if cliente["codigo"] == veiculo["codigo_cliente"]
#             ),
#             None
#         )
#         nome_cliente = cliente["nome"] if cliente else "Cliente não encontrado"

#         print(f"\nCódigo: {veiculo['codigo']}")
#         print(f"Cliente responsável: {nome_cliente}")
#         print(f"Marca: {veiculo['marca']}")
#         print(f"Modelo: {veiculo['modelo']}")
#         print(f"Ano: {veiculo['ano']}")
#         print(f"Placa: {veiculo['placa']}")

# def main():
#     while True:
#         exibir_menu()
#         opcao = input("Escolha uma opção: ").strip()

#         match opcao:
#             case "1":
#                 cadastro_cliente(clientes)
#             case "2":
#                 cadastro_veiculo(clientes, veiculos)
#             case "3":
#                 editar_cliente(clientes)
#             case "4":
#                 editar_veiculo(veiculos)
#             case "5":
#                 listar_clientes()
#             case "6":
#                 listar_veiculos()
#             case "0":
#                 print("Encerrando o teste de cadastros.")
#                 break
#             case _:
#                 print("Opção inválida! Escolha uma opção do menu.")


# if __name__ == "__main__":
#     main()