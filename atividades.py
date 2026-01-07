print("------------------------------------------------")
print("ATIVIDADE 1: Programa de Saudação")
print("------------------------------------------------")

# 1. Imprime a mensagem na tela
print("Olá, mundo!")


print("\n------------------------------------------------")
print("ATIVIDADE 2: Calculadora de Soma")
print("------------------------------------------------")

# 2. Declaração das variáveis e cálculo
numero1 = 12
numero2 = 14
soma = numero1 + numero2

# O 'f' antes das aspas permite colocar variáveis dentro do texto usando {}
print(f"A soma de {numero1} + {numero2} é igual a: {soma}")


print("\n------------------------------------------------")
print("ATIVIDADE 3: Calculadora de Volume")
print("------------------------------------------------")

# 3. Definição das dimensões e fórmula do volume
comprimento = 12
largura = 14
altura = 20

volume = comprimento * largura * altura

print(f"Dimensões: {comprimento}cm x {largura}cm x {altura}cm")
print(f"O volume da caixa é: {volume} cm³")


print("\n------------------------------------------------")
print("ATIVIDADE 4: Calculadora de Preço Total")
print("------------------------------------------------")

# 4. Detalhes do produto e cálculo
nome_produto = "Cadeira Infantil"
preco_unitario = 12.40
quantidade = 3

preco_total = preco_unitario * quantidade

# Exibindo as informações
print("DETALHES DA COMPRA:")
print(f"Produto: {nome_produto}")

# :.2f serve para formatar o número com 2 casas decimais
print(f"Preço Unitário: R$ {preco_unitario:.2f}") 
print(f"Quantidade: {quantidade}")
print("-------------------")
print(f"Total a Pagar: R$ {preco_total:.2f}")