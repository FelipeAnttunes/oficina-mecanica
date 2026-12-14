import dados
from datetime import datetime


def finalizar_servico():

    if len(dados.servicos) == 0:
        print("\nNão existem serviços cadastrados!")
        return

    print("\n====== FINALIZAR SERVIÇO ======")

    try:
        codigo = int(input("Digite o código do serviço: "))
    except ValueError:
        print("Código inválido! Digite apenas números.")
        return

    for servico in dados.servicos:

        if servico["codigo"] == codigo:

            if servico["status"] == "Finalizado":
                print("\nEste serviço já foi finalizado!")
                return

            servico["status"] = "Finalizado"

            servico["data_conclusao"] = datetime.now().strftime("%d/%m/%Y")

            dados.salvar_dados()

            print("\nServiço finalizado com sucesso!")
            print(f"Código: {servico['codigo']}")
            print(f"Descrição: {servico['descricao']}") 
            print(f"Data de conclusão: {servico['data_conclusao']}")

            return

    print("\nServiço não encontrado!")


def faturamento():

    print("\n===== FATURAMENTO DA OFICINA =====")

    if len(dados.servicos) == 0:
        print("\nNenhum serviço registrado!")
        return

    total_servicos = len(dados.servicos)

    em_andamento = 0
    finalizados = 0

    valor_finalizados = 0
    valor_andamento = 0

    for servico in dados.servicos:

        if servico["status"] == "Finalizado":

            finalizados += 1
            valor_finalizados += servico["valor"]

        elif servico["status"] == "Em andamento":

            em_andamento += 1
            valor_andamento += servico["valor"]

    faturamento_geral = valor_finalizados + valor_andamento

    print(f"\nQuantidade total de serviços: {total_servicos}")

    print(f"Serviços em andamento: {em_andamento}")

    print(f"Serviços finalizados: {finalizados}")

    print(f"\nValor dos serviços finalizados: R${valor_finalizados:.2f}")

    print(f"Valor dos serviços em andamento: R${valor_andamento:.2f}")

    print(f"Faturamento geral: R${faturamento_geral}")

    print(f"Faturamento recebido: R${valor_finalizados}")

    print("============================================")
