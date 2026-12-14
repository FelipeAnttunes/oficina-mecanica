from datetime import date
import re

'''Gera o proximo codigo a partir da lista de resgitros'''
def gerar_codigo(lista):
    return max((registro["codigo"] for registro in lista), default=0) + 1


def buscar_registro(lista, codigo):
    for registro in lista:
        if registro["codigo"] == codigo:
            return registro
    return None

def entrada(mensagem):
    valor = input(mensagem).strip()
    if valor == "0": 
        return None
    return valor

'''faz a validacao do cpf utilizando regra matematica''' 
def valida_cpf(cpf):
    cpf = re.sub(r"\D", "", cpf)

    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
    digito_1 = (soma * 10 % 11) % 10

    soma = sum(int(cpf[i]) * (11 - i) for i in range(10))    
    digito_2 = (soma * 10 % 11) % 10

    return cpf[-2:] == f"{digito_1}{digito_2}"


def cadastro_cliente(clientes):
    
    print("\n     CADASTRO DE CLIENTES     ")
    print("Digite 0 (zero) para cancelar.")

    while True:
        nome = entrada("Nome completo: ")
        if nome is None:
            print("Cadastro cancelado!")
            return None
        if not nome or not any(letra.isalpha() for letra in nome):
            print("Nome inválido!")
            continue
        break    
    
    while True:
        telefone = entrada("Telefone com DDD: ")

        if telefone is None:
            print("Cadastro cancelado!")
            return None
        telefone = re.sub(r"\D", "", telefone)
        if len(telefone) != 11:
            print("Telefone inválido!")
            continue
        break

    while True:
        cpf = entrada("CPF: ")

        if cpf is None:
            print("Cadastro cancelado!")
            return None
        '''Remove caracteres nao numericos'''
        cpf = re.sub(r"\D", "", cpf)
        if not valida_cpf(cpf):
            print("CPF inválido. Verifique os numeros informados.")
            continue

        if any(re.sub(r"\D", "", cliente["cpf"]) == cpf for cliente in clientes):
            print("CPF já cadastrado!")
            continue
        break    

    cliente = {
        "codigo": gerar_codigo(clientes),
        "nome": nome,
        "telefone": telefone,
        "cpf": cpf
    }

    while True:
        print("\n      REVISÃO DO CADASTRO     ")
        print(f"Código: {cliente['codigo']}")
        print(f"Nome: {cliente['nome']}")
        print(f"Telefone: {cliente['telefone']}")
        print(f"CPF: {cliente['cpf']}")

        print("\n1 - Confirmar cadastro")
        print("2 - Corrigir cadastro")
        print("0 - Cancelar cadastro")
        opcao = input("Escolha uma opção: ").strip()

        match opcao:
            case "1":
                clientes.append(cliente)
                print("Cliente cadastrado com sucesso!")
                return cliente
            case "2":
                print("\n1 - Nome")
                print("2 - Telefone")
                print("3 - CPF")

                campo = input("Qual campo deseja corrigir? ").strip()    
                match campo:
                    case "1":
                        while True:
                            nome = entrada("Nome completo: ")
                            if nome is None: 
                                break
                            '''Verifica se o nome contem apenas letras'''
                            if nome and any(letra.isalpha() for letra in nome):
                                cliente["nome"] = nome
                                break
                            print("Nome inválido!")
                    case "2":
                        while True:
                            telefone = entrada("Telefone com DDD: ")
                            if telefone is None:
                                break
                            telefone = re.sub(r"\D", "", telefone)
                            if len(telefone) in (10, 11):
                                cliente["telefone"] = telefone
                                break
                            print("Telefone inválido")
                    case "3":
                        while True:
                            cpf = entrada("Novo CPF: ")
                            if cpf is None:
                                break
                            cpf = re.sub(r"\D", "", cpf)
                            if not valida_cpf(cpf):
                                print("CPF inválido!")
                                continue
                            duplicado = any(
                                re.sub(r"\D", "", outro["cpf"]) == cpf 
                                for outro in clientes )
                            if duplicado:
                                print("CPF já cadastrado!")
                                continue
                            cliente["cpf"] = cpf
                            break
                    case _:
                        print("Opção inválida!")
            case "0":
                print("Cadastro cancelado!")
                return None
            case _:
                print("Opção inválida!")


def cadastro_veiculo(clientes, veiculos):

    if not clientes:
        print("Nenhum cliente cadastrado!")
        return 

    print("\n     CADASTRO DE VEÍCULOS     ")
    print("Digite 0 (zero) para cancelar.")
    print("\n Clientes cadastrados:")
    for cliente in clientes:
        print(f"{cliente['codigo']} - {cliente['nome']}")

    while True:
        codigo_cliente = entrada("\nCódigo do cliente responsável: ")
        if codigo_cliente is None:
            print("Cadastro cancelado!")
            return None
        if not codigo_cliente.isdigit():
            print("Informe o código do cliente!")
            continue

        cliente = buscar_registro(clientes, int(codigo_cliente))  
        if cliente is None:
            print("Cliente não encontrado!")
            continue
        break

    while True:
        marca = entrada("Marca: ")
        if marca is None:
            print("Cadastro cancelado!")
            return None
        if marca:
            break
        print("A marca é obrigatória!")

    while True:
        modelo = entrada("Modelo: ")
        if modelo is None:
            print("Cadastro cancelado!")
            return None
        if modelo:
            break
        print("O modelo é obrigatório!")

    while True:
        ano = entrada("Ano de fabricação: ")
        if ano is None:
            print("Cadastro cancelado!")
            return None

        try:
            ano = int(ano)
        except ValueError:
            print("Informe um ano numérico!")
            continue

        if 1886 <= ano <= date.today().year:
            break
        print(f"Informe um ano entre 1886 e {date.today().year}.")

    while True:
        placa = entrada("Placa: ") 
        if placa is None:
            print("Cadastro cancelado!")
            return None
        '''Verifica se a placa esta nos dois padroes brasileiros antigo e o Mercosul'''
        placa = re.sub(r"[^A-Z0-9]", "", placa.upper())
        placa_valida = (
            re.fullmatch(r"^[A-Z]{3}[0-9]{4}", placa) or
            re.fullmatch(r"^[A-Z]{3}[0-9][A-Z][0-9]{2}", placa)
        )    
        if not placa_valida:
            print("Placa inválida!")
            continue
        duplicada = any(
            re.sub(r"[^A-Z0-9]", "", veiculo["placa"].upper()) == placa
            for veiculo in veiculos)
        if duplicada:
            print("Placa já cadastrada!")
            continue
        break

    veiculo = {
        "codigo": gerar_codigo(veiculos),
        "codigo_cliente": cliente["codigo"],
        "marca": marca,
        "modelo": modelo,
        "ano": ano,
        "placa": placa
    } 

    while True:
        print("\n     REVISÃO DO CADASTRO     ")
        print(f"Cliente responsável: {cliente['nome']}")
        print(f"Código do vepiculo: {veiculo['codigo']}")
        print(f"Marca: {veiculo['marca']}")
        print(f"Modelo: {veiculo['modelo']}")
        print(f"Ano: {veiculo['ano']}")
        print(f"Placa: {veiculo['placa']}")

        print("\n1 - Confirme cadastro")
        print("2 - Corrigir cadastro")
        print("0 - Cancelar cadastro")

        opcao = input("Escolha uma opção: ").strip()
        match opcao:
            case "1":
                veiculos.append(veiculo)
                print("Veículo cadastrado com sucesso!")
                return veiculo
            case "2":
                print("\n1- Marca")
                print("2 - Modelo")
                print("3 - Ano")
                print("4 - Placa")

                campo = input("Qual campo deseja corrigir? ")
                match campo:
                    case "1":
                        while True:
                            marca = entrada("Nova marca: ")
                            if marca is None:
                                break
                            if marca: 
                                veiculo["marca"] = marca
                                break  
                            print("A marca é obirgatória!")
                    case "2":
                        while True:
                            modelo = entrada("Novo modelo: ")
                            if modelo is None:
                                break
                            if modelo:
                                veiculo["modelo"] = modelo
                                break
                            print("O modelo é obrigatório!")
                    case "3":
                        while True:
                            ano = entrada("Novo ano: ")
                            if ano is None:
                                break
                            try:
                                ano = int(ano)
                            except ValueError:
                                print("O ano deve ser um número!")
                                continue
                            if 1886 <= ano <= date.today().year:
                                veiculo["ano"] = ano
                                break
                            print(f"O ano deve estar entre 1886 e {date.today().year}")
                    case "4":
                        while True:
                            placa = entrada("Nova placa: ")

                            if placa is None:
                                break

                            placa = re.sub(r"[^A-Z0-9]", "", placa.upper())
                            placa_valida = (
                                re.fullmatch(r"[A-Z]{3}[0-9]{4}", placa)
                                or re.fullmatch(r"[A-Z]{3}[0-9][A-Z][0-9]{2}", placa)
                            )

                            if not placa_valida:
                                print("Placa inválida.")
                                continue

                            duplicada = any(
                                re.sub(r"[^A-Z0-9]", "", outro["placa"].upper()) == placa
                                for outro in veiculos
                            )
                            if duplicada:
                                print("Essa placa já está cadastrada.")
                                continue

                            veiculo["placa"] = placa
                            break
                    case _:
                        print("Opção inválida!")
                        
            case "0":
                print("Cadastro cancelado!")
                return None
            case _:
                print("Opção inválida!")
                

def editar_cliente(clientes):
    if not clientes:
        print("Nenhum cliente cadastrado!")
        return

    print("\n      EDITAR CLIENTE      ")
    for cliente in clientes:
        print(f"{cliente['codigo']} - {cliente['nome']}")

    codigo = entrada("\nCódigo do cliente: ")    
    if codigo is None:
        print("Código inválido!")
        return
    if not codigo.isdigit():
        print("Código inválido!")
        return

    cliente = buscar_registro(clientes, int(codigo))
    if cliente is None:
        print("Cliente não encontrado.")
        return

    while True:
        print(f"Editando: {cliente['nome']}")
        print("1 - Nome")
        print("2 - Telefone")
        print("3 - CPF")    
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ").strip()
        match opcao:
            case "1":
                nome = entrada("Novo nome: ")
                if nome is None:
                    continue
                if nome and any(letra.isalpha() for letra in nome):
                    cliente["nome"] = nome
                    print("Nome atualizado!")
                else:
                    print("Nome inválido!")
            case "2":
                telefone = entrada("Novo telefone com DDD: ")
                if telefone is None:
                    continue
                telefone = re.sub(r"\D", "", telefone)
                if len(telefone) in (10, 11):
                    cliente["telefone"] = telefone
                    print("Telefone atualizado!")
                else:
                    print("Telefone inválido!")   
            case "3":
                cpf = entrada("Novo CPF: ")
                if cpf is None:
                    continue
                
                cpf = re.sub(r"\D", "", cpf)
                if not valida_cpf(cpf):
                    print("CPF inválido.")
                    continue

                duplicado = any(
                    outro["codigo"] != cliente["codigo"]
                    and re.sub(r"\D", "", outro["cpf"]) == cpf
                    for outro in clientes
                )
                if duplicado: 
                    print("CPF já cadastrado!")
                    continue
                cliente["cpf"] = cpf
                print("CPF atualizado!")
            case "0":
                return
            case _:
                print("Opção inválida!") 


def editar_veiculo(veiculos):

    if not veiculos:
        print("Não há veículos cadastrados.")
        return

    print("\n      EDITAR VEÍCULO      ")
    for veiculo in veiculos:
        print(f"{veiculo['codigo']} - "
        f"{veiculo['marca']} {veiculo['modelo']} "
        f"({veiculo['ano']}) - {veiculo['placa']}") 

    codigo = entrada("\nCódigo do vículo: ")
    if codigo is None:
        return
    if not codigo.isdigit():
        print("Código inválido!")
        return

    veiculo = buscar_registro(veiculos, int(codigo))
    if veiculo is None:
        print("Veículo não encontrado!")
        return

    while True:
        print(f"\nEditando: {veiculo['marca']} {veiculo['modelo']}")
        print("1 - Marca")
        print("2 - Modelo")
        print("3 - Ano")
        print("4 - Placa")
        print("0 - Voltar")
        opcao = entrada("Escolha uma opção: ")
        match opcao:
            case "1":
                marca = entrada("Nova marca: ")
                if marca is None:
                    continue
                if marca:
                    veiculo["marca"] = marca
                    print("Marca atualizada!")
                else:
                    print("Marca inválida.")
            case "2":
                modelo = entrada("Novo modelo: ")
                if modelo is None:
                    continue
                if modelo:
                    veiculo["modelo"] = modelo
                    print("Modelo atualizado!")
                else:
                    print("Modelo inválido.")    
            case "3":
                ano = entrada("Novo ano: ")
                if ano is None:
                    continue
                try:
                    ano = int(ano)
                except ValueError:
                    print("Informe um ano numérico.")
                    continue
                if 1886 <= ano <= date.today().year:
                    veiculo["ano"] = ano
                    print("Ano atualizado.")
                else:
                    print(f"Informe um ano entre 1886 e {date.today().year}.")                     
            case "4":
                placa = entrada("Nova placa: ")
                if placa is None:
                    continue
                placa = re.sub(r"[^A-Z0-9]", "", placa.upper())
                placa_valida = (
                    re.fullmatch(r"[A-Z]{3}[0-9]{4}", placa)
                    or re.fullmatch(r"[A-Z]{3}[0-9][A-Z][0-9]{2}", placa)
                )
                if not placa_valida:
                    print("Placa inválida.")
                    continue
                duplicada = any(
                    outro["codigo"] != veiculo["codigo"]
                    and re.sub(r"[^A-Z0-9]", "", outro["placa"].upper()) == placa
                    for outro in veiculos)
                if duplicada:
                    print("Essa placa já pertence a outro veículo.")
                    continue
                veiculo["placa"] = placa
                print("Placa atualizada!")
            case None:
                return
            case _:
                print("Opção inválida!")
