from datetime import datetime

menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 1000
extrato = [] # Usando lista de dicionário
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            data_hora_atual = datetime.now() # Armazenar a data e hora atual
            extrato.append({
                "Data": data_hora_atual.strftime("%d/%m/%Y %H:%M:%S"), # Formatar a exibição data e hora 
                "Operação": "Depósito",
                "Valor": f"R$ {valor:.2f}"
            })
        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print("Operação falhou! SALDO INSUFICIENTE!")

        elif excedeu_limite:
            print(f"Operação falhou! O valor do saque excede o limite de R$ {limite:.2f}.")

        elif excedeu_saques:
            print("Operação falhou! Número máximo de saques excedido.")

        elif valor > 0:
            saldo -= valor
            #extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1
            data_hora_atual = datetime.now() # Armazenar a data e hora atual
            extrato.append({
                "Data": data_hora_atual.strftime("%d/%m/%Y %H:%M:%S"), # Formatar a exibição data e hora 
                "Operação": "Saque",
                "Valor": f"R$ {valor:.2f}"
            })

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "e":
        print("\n=================== EXTRATO ===================")
        if not extrato:
            print("Não foram realizadas movimentações.")
        else:
            print(f"{'Data':<23}{'Operação':<12}{'Valor':<13}")
            print('-'*47)
            for mov in extrato:
                print(f"{mov['Data']:<23}{mov['Operação']:<12}{mov['Valor']:<13}")
        
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("===============================================")

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
