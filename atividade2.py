print("------------------------------------------------")
print("ATIVIDADE 1: Conversor de Moeda")
print("------------------------------------------------")

valor_reais = 100.00
taxa_dolar = 5.20
taxa_euro = 6.15

# Conversão: divide o valor em reais pela taxa da moeda estrangeira
valor_em_dolar = valor_reais / taxa_dolar
valor_em_euro = valor_reais / taxa_euro

print(f"Valor original: R$ {valor_reais:.2f}")
print(f"Convertido para Dólares: US$ {valor_em_dolar:.2f}")
print(f"Convertido para Euros: € {valor_em_euro:.2f}")


print("\n------------------------------------------------")
print("ATIVIDADE 2: Calculadora de Desconto")
print("------------------------------------------------")

nome_produto = "Camiseta"
preco_original = 50.00
porcentagem_desconto = 20

# Cálculo: Descobre quanto vale 20% e subtrai do original
valor_do_desconto = preco_original * (porcentagem_desconto / 100)
preco_final = preco_original - valor_do_desconto

print(f"Produto: {nome_produto}")
print(f"Preço Original: R$ {preco_original:.2f}")
print(f"Desconto aplicado: {porcentagem_desconto}% (R$ {valor_do_desconto:.2f})")
print(f"Preço Final: R$ {preco_final:.2f}")


print("\n------------------------------------------------")
print("ATIVIDADE 3: Calculadora de Média Escolar")
print("------------------------------------------------")

nota1 = 7.5
nota2 = 8.0
nota3 = 6.5

# Atenção: Os parênteses () são obrigatórios para somar antes de dividir
media = (nota1 + nota2 + nota3) / 3

print(f"Notas do aluno: {nota1} | {nota2} | {nota3}")
print(f"Média Final: {media:.2f}")


print("\n------------------------------------------------")
print("ATIVIDADE 4: Calculadora de Consumo de Combustível")
print("------------------------------------------------")

distancia_percorrida = 300  # em km
combustivel_gasto = 25      # em litros

# Consumo médio = Distância dividida pelo combustível
consumo_medio = distancia_percorrida / combustivel_gasto

print(f"Distância: {distancia_percorrida} km")
print(f"Combustível Gasto: {combustivel_gasto} litros")
print(f"Consumo Médio: {consumo_medio:.2f} km/l")