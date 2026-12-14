import json
import os

clientes = []
veiculos = []
servicos = []


def salvar_dados():

    dados = {"clientes": clientes, "veiculos": veiculos, "servicos": servicos}

    with open("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)

    print("Dados salvos com sucesso!")


def carregar_dados():

    global clientes, veiculos, servicos

    if os.path.exists("dados.json"):

        with open("dados.json", "r", encoding="utf-8") as arquivo:

            dados = json.load(arquivo)

            clientes = dados.get("clientes", [])
            veiculos = dados.get("veiculos", [])
            servicos = dados.get("servicos", [])

        print("Dados carregados com sucesso!")

    else:
        print("Arquivo de dados não encontrado. Inciando sistema vazio.")
