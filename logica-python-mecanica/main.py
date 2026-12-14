import time

import dados
import financeiro

# from cadastros import cadastrar_cliente, cadastrar_veiculo
# from listagem import listar_veiculos
# from servicos import registrar_servico, consultar_servicos

largura = 40


def menu_principal():

    while True:

        print("\n" + "=" * largura)
        print("OFICINA MECÂNICA".center(largura))
        print("=" * largura)
        print("1 - Cadastro de Cliente")
        print("2 - Cadastro de Veículo")
        print("3 - Registrar Serviço")
        print("4 - Listar Veículos")
        print("5 - Consultar Serviços")
        print("6 - Finalizar Serviço")
        print("7 - Faturamento")
        print("0 - Sair do Programa")
        print("======================================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("Cadastro de Cliente")
            time.sleep(2)

        elif opcao == "2":
            print("Cadastro de Veículo")
            time.sleep(2)

        elif opcao == "3":
            print("Registrar Serviço")
            time.sleep(2)

        elif opcao == "4":
            print("Listar Veículos")
            time.sleep(2)

        elif opcao == "5":
            print("Consultar Serviços")
            time.sleep(2)

        elif opcao == "6":
            financeiro.finalizar_servico()
            time.sleep(2)

        elif opcao == "7":
            financeiro.faturamento()
            time.sleep(2)

        elif opcao == "0":
            print("Encerrando o programa...")
            break

        else:
            print("Opção inválida! Tente novamente.")
            time.sleep(2)


if __name__ == "__main__":

    dados.carregar_dados()

    menu_principal()
