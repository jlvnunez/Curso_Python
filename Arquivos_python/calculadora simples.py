# --- Calculadora Simples em Python ---

def calculadora():
    print("--- Bem-vindo à Calculadora do Parceiro ---")
    
    # Passo 1: Receber os números do utilizador
    # Usamos float() para permitir números decimais (ex: 5.5)
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    # Passo 2: Mostrar as opções de operação
    print("\nEscolha a operação:")
    print("1. Soma (+)")
    print("2. Subtração (-)")
    print("3. Multiplicação (*)")
    print("4. Divisão (/)")

    escolha = input("\nDigite o número da operação (1/2/3/4): ")

    # Passo 3: Lógica para calcular o resultado
    if escolha == '1':
        resultado = num1 + num2
        print(f"\nResultado: {num1} + {num2} = {resultado}")
        
    elif escolha == '2':
        resultado = num1 - num2
        print(f"\nResultado: {num1} - {num2} = {resultado}")
        
    elif escolha == '3':
        resultado = num1 * num2
        print(f"\nResultado: {num1} * {num2} = {resultado}")
        
    elif escolha == '4':
        # Verificação de segurança: não se pode dividir por zero!
        if num2 != 0:
            resultado = num1 / num2
            print(f"\nResultado: {num1} / {num2} = {resultado}")
        else:
            print("\nErro: Não é possível dividir por zero!")
            
    else:
        print("\nOpção inválida! Tenta novamente.")

# Executar a função
calculadora()
