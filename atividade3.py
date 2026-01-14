# --- 1. Classificador de Idade ---
def classificar_idade():
    print("\n--- 1. Classificador de Idade ---")
    try:
        idade = int(input("Por favor, digite a sua idade: "))
        
        if idade < 0:
            print("Idade inválida.")
        elif idade <= 12:
            print(f"Com {idade} anos, você é classificado como: Criança.")
        elif idade <= 17:
            print(f"Com {idade} anos, você é classificado como: Adolescente.")
        elif idade <= 59:
            print(f"Com {idade} anos, você é classificado como: Adulto.")
        else:
            print(f"Com {idade} anos, você é classificado como: Idoso.")
    except ValueError:
        print("Erro: Por favor, digite um número inteiro para a idade.")

# --- 2. Calculadora de IMC ---
def calcular_imc():
    print("\n--- 2. Calculadora de IMC ---")
    try:
        peso = float(input("Digite seu peso em kg (ex: 70.5): "))
        altura = float(input("Digite sua altura em metros (ex: 1.75): "))
        
        imc = peso / (altura ** 2)
        
        classificacao = ""
        if imc < 18.5:
            classificacao = "Abaixo do peso"
        elif imc < 25:
            classificacao = "Peso normal"
        elif imc < 30:
            classificacao = "Sobrepeso"
        else:
            classificacao = "Obeso"
            
        print(f"Seu IMC é: {imc:.2f}")
        print(f"Classificação: {classificacao}")
    except ValueError:
        print("Erro: Use ponto ao invés de vírgula para decimais (ex: 1.75).")

# --- 3. Conversor de Temperatura ---
def converter_temperatura():
    print("\n--- 3. Conversor de Temperatura ---")
    print("Escolha a conversão:")
    print("1. Celsius para Fahrenheit")
    print("2. Celsius para Kelvin")
    print("3. Fahrenheit para Celsius")
    print("4. Fahrenheit para Kelvin")
    print("5. Kelvin para Celsius")
    print("6. Kelvin para Fahrenheit")
    
    opcao = input("Opção (1-6): ")
    
    try:
        temp = float(input("Digite a temperatura a ser convertida: "))
        resultado = 0
        unidade = ""
        
        if opcao == '1': # C -> F
            resultado = (temp * 9/5) + 32
            unidade = "°F"
        elif opcao == '2': # C -> K
            resultado = temp + 273.15
            unidade = "K"
        elif opcao == '3': # F -> C
            resultado = (temp - 32) * 5/9
            unidade = "°C"
        elif opcao == '4': # F -> K
            resultado = ((temp - 32) * 5/9) + 273.15
            unidade = "K"
        elif opcao == '5': # K -> C
            resultado = temp - 273.15
            unidade = "°C"
        elif opcao == '6': # K -> F
            resultado = (temp - 273.15) * 9/5 + 32
            unidade = "°F"
        else:
            print("Opção inválida.")
            return

        print(f"A temperatura convertida é: {resultado:.2f}{unidade}")
    except ValueError:
        print("Erro: Digite apenas números válidos.")

# --- 4. Verificador de Ano Bissexto ---
def verificar_ano_bissexto():
    print("\n--- 4. Verificador de Ano Bissexto ---")
    try:
        ano = int(input("Digite o ano que deseja verificar (ex: 2024): "))
        
        # A lógica: Divisível por 4 E (NÃO divisível por 100 OU divisível por 400)
        if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
            print(f"O ano {ano} É bissexto.")
        else:
            print(f"O ano {ano} NÃO é bissexto.")
    except ValueError:
        print("Erro: Digite um ano válido.")

# --- MENU PRINCIPAL (Para rodar tudo) ---
def main():
    while True:
        print("\n" + "="*30)
        print(" MENU DE EXERCÍCIOS ")
        print("="*30)
        print("1 - Classificador de Idade")
        print("2 - Calculadora de IMC")
        print("3 - Conversor de Temperatura")
        print("4 - Verificador de Ano Bissexto")
        print("0 - Sair")
        
        escolha = input("\nEscolha um exercício para rodar: ")
        
        if escolha == '1':
            classificar_idade()
        elif escolha == '2':
            calcular_imc()
        elif escolha == '3':
            converter_temperatura()
        elif escolha == '4':
            verificar_ano_bissexto()
        elif escolha == '0':
            print("Saindo do programa... Bons estudos!")
            break
        else:
            print("Opção inválida, tente novamente.")

# Executa o programa
if __name__ == "__main__":
    main()