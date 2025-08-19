# SISTEMA BANCARIO PROJETO SIMPLES

menu = """
[d] depositar
[s] sacar
[e] extrato
[q] sair

=> """

print("seja bem vindo ao sistema bancario!")
nome_usuario = str(input("digite seu nome:"))
print("selecione uma opcao %s." % (nome_usuario))

saldo = 0
limite = 500 
extrato = ""
numero_saques = 0
limite_saque = 3

while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("informe o valor do deposito:"))
        
        if valor > 0:
            saldo += valor
            extrato += f"deposito: R$ {valor:.2f}\n"

        else:
            print("operacao falhou! o valor inserido e invalido")

    elif opcao == "s":
        valor = float(input("informe o valor do saque"))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= limite_saque

        if excedeu_saldo:
            print ("operacao falhou! voce nao tem saldo suficiente.")

        elif excedeu_limite:
            print("operacao falhou! voce o valor do saldo excede o limite.")

        elif excedeu_saques:
         print("operacao falhou! voce atingiu o limite de saques diarios.")

        elif valor > 0:
            saldo -= valor
            extrato += f"saque: R$ {valor:.2f}\n"
            numero_saques += 1 

        else:
            print("operacao falhou! o valor informado e invalido.")

        
    elif opcao == "e":
        print("\n========= EXTRATO ========")
        print("nao foram realizados movimentacoes." if not extrato else extrato)
        print(f"\nsaldo: R$ {saldo:.2f}")
        print("============================")

    elif opcao == "q":
        break

    else:
        print("operacao invalida,por favor insira novamente a operacao desejada.")