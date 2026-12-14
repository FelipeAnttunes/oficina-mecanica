import time

import cadastros
import dados
import financeiro
import servicos
import listagem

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
        print("8 - Editar Cliente")
        print("9 - Editar Veículos")
        print("10 - Listar Clientes")
        print("0 - Sair do Programa")
        print("======================================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cliente = cadastros.cadastro_cliente(dados.clientes)
            if cliente is not None:
                dados.salvar_dados()
            time.sleep(2)

        elif opcao == "2":
            veiculo = cadastros.cadastro_veiculo(dados.clientes, dados.veiculos)
            if veiculo is not None:
                dados.salvar_dados()
            time.sleep(2)

        elif opcao == "3":
            servico = servicos.registrar_servico(dados.veiculos, dados.servicos)

            if servico is not None:
                dados.salvar_dados()

            time.sleep(2)

        elif opcao == "4":
            listagem.listar_veiculos(dados.veiculos, dados.clientes)
            time.sleep(2)

        elif opcao == "5":
            servicos.consultar_servicos(dados.veiculos, dados.servicos)
            time.sleep(2)

        elif opcao == "6":
            financeiro.finalizar_servico()
            time.sleep(2)

        elif opcao == "7":
            financeiro.faturamento()
            time.sleep(2)

        elif opcao == "8":
            cadastros.editar_cliente(dados.clientes)
            dados.salvar_dados()

        elif opcao == "9":
            cadastros.editar_veiculo(dados.veiculos)
            dados.salvar_dados()

        elif opcao == "10":
            listagem.listar_clientes(dados.clientes)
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
