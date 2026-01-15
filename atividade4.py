print("------------------------------------------------")
print("ATIVIDADE 1: Calculadora Básica")
print("------------------------------------------------")

# Pedimos os números primeiro
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
operacao = input("Qual operação deseja? (+, -, *, /): ")

if operacao == "+":
    resultado = num1 + num2
    print(f"Resultado: {num1} + {num2} = {resultado}")
elif operacao == "-":
    resultado = num1 - num2
    print(f"Resultado: {num1} - {num2} = {resultado}")
elif operacao == "*":
    resultado = num1 * num2
    print(f"Resultado: {num1} * {num2} = {resultado}")
elif operacao == "/":
    # Verificação de segurança: não existe divisão por zero!
    if num2 != 0:
        resultado = num1 / num2
        print(f"Resultado: {num1} / {num2} = {resultado}")
    else:
        print("Erro: Não é possível dividir por zero.")
else:
    print("Operação inválida.")


print("\n------------------------------------------------")
print("ATIVIDADE 2: Média da Turma")
print("------------------------------------------------")

quantidade_alunos = int(input("Quantos alunos tem na turma? "))
soma_notas = 0

# O 'range' cria uma sequência de números para o loop rodar
for i in range(quantidade_alunos):
    nota = float(input(f"Digite a nota do aluno {i+1}: "))
    soma_notas = soma_notas + nota # Acumula a nota na soma total

if quantidade_alunos > 0:
    media = soma_notas / quantidade_alunos
    print(f"A média da turma é: {media:.2f}")
else:
    print("Nenhum aluno registrado.")


print("\n------------------------------------------------")
print("ATIVIDADE 3: Verificador de Senha")
print("------------------------------------------------")

senha = input("Crie uma senha: ")

# Critério A: Tamanho
tamanho_valido = len(senha) >= 8

# Critério B: Conter número
# Vamos assumir que não tem número (False) e procurar um dígito
tem_numero = False
for caractere in senha:
    if caractere.isdigit(): # .isdigit() verifica se é um número (0-9)
        tem_numero = True
        break # Se achou um número, pode parar de procurar

# Verificação Final
if tamanho_valido and tem_numero:
    print("✅ Senha válida! Ela é segura.")
else:
    print("❌ Senha inválida.")
    if not tamanho_valido:
        print("- Precisa ter pelo menos 8 caracteres.")
    if not tem_numero:
        print("- Precisa ter pelo menos um número.")


print("\n------------------------------------------------")
print("ATIVIDADE 4: Contador de Pares e Ímpares")
print("------------------------------------------------")

qtd_numeros = int(input("Quantos números você quer analisar? "))

pares = 0
impares = 0

for i in range(qtd_numeros):
    numero = int(input(f"Digite o {i+1}º número: "))
    
    # O operador % (módulo) pega o resto da divisão
    # Se o resto da divisão por 2 for 0, é par.
    if numero % 2 == 0:
        print(f"-> {numero} é PAR")
        pares += 1 # Aumenta o contador de pares
    else:
        print(f"-> {numero} é ÍMPAR")
        impares += 1 # Aumenta o contador de ímpares

print("-------------------")
print(f"Total de Pares: {pares}")
print(f"Total de Ímpares: {impares}")