def somar(x, y):
    return x + y

def subtrair(x, y):
    return x - y

def multiplicar(x, y):
    return x * y

def dividir(x, y):
    if y == 0:
        return "Erro: Divisão por zero não é permitida!"
    return x / y

def calculadora():
    print("--- Calculadora em Python ---")
    
    while True:
        print("\nEscolha a operação:")
        print("1. Soma (+)")
        print("2. Subtração (-)")
        print("3. Multiplicação (*)")
        print("4. Divisão (/)")
        print("5. Sair")
        
        escolha = input("Digite sua opção (1/2/3/4/5): ").strip()
        
        if escolha == '5':
            print("Encerrando a calculadora. Até mais!")
            break
            
        if escolha in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Erro: Por favor, digite apenas números válidos.")
                continue
                
            if escolha == '1':
                print(f"\nResultado: {num1} + {num2} = {somar(num1, num2)}")
            elif escolha == '2':
                print(f"\nResultado: {num1} - {num2} = {subtrair(num1, num2)}")
            elif escolha == '3':
                print(f"\nResultado: {num1} * {num2} = {multiplicar(num1, num2)}")
            elif escolha == '4':
                print(f"\nResultado: {num1} / {num2} = {dividir(num1, num2)}")
        else:
            print("Opção inválida! Tente novamente.")

# Executa o programa
if __name__ == "__main__":
    calculadora()
