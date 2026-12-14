from datetime import datetime

SERVICOS_DISPONIVEIS  = {
    1: ("Troca de oleo", 180.00),
    2: ("Alinhamento", 100.00),
    3: ("Balanceamento", 80.00),
    4: ("Revisao completa", 450.00),
    5: ("Troca de pastilhas de freio", 250.00),
    6: ("Diagnostico eletronico", 120.00)
}
 
 
def gerar_codigo_servico(servicos):
    if len(servicos) == 0:
        return 1
 
    return max(servico["codigo"] for servico in servicos) + 1
 
 
def registrar_servico(veiculos, servicos):
 
    if len(veiculos) == 0:
        print("\nNenhum veiculo cadastrado!")
        return
 
    placa = input("\nDigite a placa do veiculo: ").strip().upper()
 
    veiculo_encontrado = None
 
    for veiculo in veiculos:
        if veiculo["placa"].upper() == placa:
            veiculo_encontrado = veiculo
            break
 
    if veiculo_encontrado is None:
        print("\nVeiculo nao encontrado!")
        return
 
    print("\n========== SERVICOS DISPONIVEIS ==========")
 
    for codigo, dados in SERVICOS_DISPONIVEIS.items():
        descricao, valor = dados
        print(f"{codigo} - {descricao} - R$ {valor:.2f}")
 
    try:
        opcao = int(input("\nEscolha o servico: "))
    except ValueError:
        print("\nOpcao invalida!")
        return
 
    if opcao not in SERVICOS_DISPONIVEIS:
        print("\nServico inexistente!")
        return
 
    descricao, valor = SERVICOS_DISPONIVEIS[opcao]
 
    novo_servico = {
        "codigo": gerar_codigo_servico(servicos),
        "placa": placa,
        "descricao": descricao,
        "valor": valor,
        "data_entrada": datetime.now().strftime("%d/%m/%Y"),
        "data_conclusao": None,
        "status": "Em andamento"
    }
 
    servicos.append(novo_servico)
 
    print("\nServico registrado com sucesso!")
    print(f"Codigo do servico: {novo_servico['codigo']}")
    
    return novo_servico
 
 
def consultar_servicos(veiculos, servicos):
 
    if len(servicos) == 0:
        print("\nNenhum servico cadastrado!")
        return
 
    placa = input("\nDigite a placa do veiculo: ").strip().upper()
 
    veiculo_encontrado = None
 
    for veiculo in veiculos:
        if veiculo["placa"].upper() == placa:
            veiculo_encontrado = veiculo
            break
 
    if veiculo_encontrado is None:
        print("\nVeiculo nao encontrado!")
        return
 
    print("\n========== DADOS DO VEICULO ==========")
    print(f"Placa: {veiculo_encontrado['placa']}")
    print(f"Marca: {veiculo_encontrado['marca']}")
    print(f"Modelo: {veiculo_encontrado['modelo']}")
    print(f"Ano: {veiculo_encontrado['ano']}")
 
    encontrou_servico = False
 
    print("\n========== SERVICOS REGISTRADOS ==========")
 
    for servico in servicos:
        if servico["placa"].upper() == placa:
 
            encontrou_servico = True
 
            print("\n--------------------------------")
            print(f"Codigo: {servico['codigo']}")
            print(f"Servico: {servico['descricao']}")
            print(f"Data de entrada: {servico['data_entrada']}")
            print(f"Valor: R$ {servico['valor']:.2f}")
            print(f"Status: {servico['status']}")
 
            if servico["data_conclusao"] is not None:
                print(f"Data de conclusao: {servico['data_conclusao']}")
 
    if not encontrou_servico:
        print("\nNenhum servico encontrado para este veiculo.")



