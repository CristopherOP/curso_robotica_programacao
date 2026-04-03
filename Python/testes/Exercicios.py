def verificaridade():
    idade = int(input("digite sua idade: "))
    if idade >= 18 :
        print("tem mais de 18 anos")
    else :
        print("tem menos de 18 anos")
    if 20 <= idade <= 30:
        print("tem mais de 18 anos e está na faixa etária entre 20 e 30 anos")
    else :
        print("tem mais de 18 anos, mas não está na faixa de 20 e 30 anos")
verificaridade()

def imprimirnumeros():
    for numero in range(1, 101):
        if numero % 2 == 0 and numero % 3 == 0:
            print(numero)
imprimirnumeros()

def calcularsalario():
    valorh = float(input("informe seu salário por hora: "))
    horast = float(input("informe a quantidade de horas trabalhadas por mês: "))
    
    salariob = valorh * horast
    impostor = salariob * 0.11
    inss = salariob * 0.08
    sindicato = salariob * 0.05
    salariol = salariob - (impostor + inss + sindicato)

    print(f"salario bruto: R${salariob:.2f} ")
    print(f"desconto imposto de renda (11%): R${impostor:.2f}")
    print(f"desconto INSS (8%): R${inss:.2f}")
    print(f"desconto sindicato (5%): R${sindicato:.2f}")
    print(f"salario liquido: R${salariol:.2f}")
calcularsalario()

def calcularajuste():
    salarioa = float(input("ingresse o salario atual: "))

    if salarioa <= 280:
        percent = 20
    elif salarioa <= 700:
        percent = 15
    elif salarioa <= 1500:
        percent = 10

    else:
        percent = 5

    aumento = salarioa * (percent / 100)
    novosal = salarioa + aumento

    print(f"salario antes do ajuste: R${salarioa:.2f}")
    print(f"percentual de aumento: {percent}%")
    print(f"valor do aumento: R${aumento:.2f}")
    print(f"novo salario depois do ajuste: R${novosal:.2f}")
calcularajuste()

def calcularcardapio():
    cardapio = {
        100: {"item": "Cachorro Quente", "preço": 1.20},
        101: {"item": "Bauru simples", "preço": 1.30},
        102: {"item": "Bauru com ovo", "preço": 1.50},
        103: {"item": "Hamburguer", "preço": 1.20},
        104: {"item": "Cheeseburguer", "preço": 1.30},
        105: {"item": "Refrigerante", "preço": 1.00}
    }
    total = 0

    while True:
        codigo = int(input(f"digite o codigo do item (digite 0 para finalizar)"))
        if codigo == 0:
            break

        if codigo in cardapio:
            quantidade = int(input(f"digite a quantidade de '{cardapio[codigo]['item']}':"))
            preçoi = cardapio[codigo]["preço"]
            totali = preçoi * quantidade
            totalp += totali

            print(f"total para '{cardapio[codigo]['item']}': R$ {totali:.2f}")
        else:
            print("codigo de item inválido. por favor, ingresse um codigo válido.")

        print(f"total do pedido: R${totalp:.2f}")
calcularcardapio()

def calcularvalor (litros, tipo_comb):
    gasol = 2.50
    alcool = 1.90

    if tipo_comb == 'A':
        if litros <= 20:
            desconto = 0.03
        else:
            desconto = 0.05
        valor_total = litros * alcool * (1 - desconto)

    elif tipo_comb == 'G':
        if litros <= 20:
            desconto = 0.04
        else:
            desconto = 0.06
        valor_total = litros * gasol * (1 - desconto)
    
    else:
        print("tipo de combustivel invalido")
        return
    
    return valor_total

    litros = float(input("digite o numero de litros vendidos: "))
    tipo_comb = input("digite o o tipo de combustivel(A-alcool, G-gasol): "). upper()

    valor_pagar = calcular_valor(litros, tipo_comb)
    print(f"valor a ser pago: R$ {valor_total:.2f}")
calcularvalor()

def calcularvalor (kg_mo, kg_ma):
    mora = 2.50
    mora5kg = 2.20
    mac = 1.80
    mac5kg = 150

    if kg_mo <= 5:
        valor_morango = kg_mo * mora
    else:
        valor_morango = kg_mo * mora5kg

    if kg_ma <= 5:
        valor_macas = kg_ma * mac
    else:
        valor_macas = kg_ma * mac5kg

    valor_total = valor_morango + valor_macas

    if (kg_mo + kg_ma) > 8 or valor_total > 25:
        desconto = 0.10
        valor_total -= valor_total * desconto

    kg_mo = float(input("digite a quantidade (em Kg) de morangos: "))
    kg_ma = float(input("digite a quantidade (em Kg) de maçãs: "))
    valor_pagar = kg_mo, kg_ma; 
    
    print(f"valor a ser pago: R$ {valor_pagar:.2f}")         
calcularvalor()

def calcular_p(divida):
    juros_pa = [0.10, 0.25, 0.20, 0.25, 0.12]
    parcelas = [100, 150, 200, 250, 300]
    valor_pa = []

    for juros, parcela in zip(juros_pa, parcelas):
        valor_jur = divida * juros
        valor_total = divida + valor_jur
        valor_par = valor_total / parcela
        valor_pa.append((valor_total, valor_jur, parcela, valor_par))
         
    dvida = float(input("digite o valo da divida: R$"))
    calcular_parcelas = 0;
    parcelas_data = calcular_parcelas(divida)

    print("\nValor da divida \tValor dos juros \tQuantidade de parcelas \tValor da parcela ")
    print("-----------------------------")
    for data in parcelas_data:
        valor_total, valor_jur, parcela, valor_par = data
        print(f"R${divida: .2f} \tR${valor_jur: .2f} \t{parcela} \t\t\tR${valor_par: .2f}")
calcular_p()