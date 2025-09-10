# calculadora.py
# Calculadora simples em Python (compatível com macOS/Linux/Windows)

def calc():
    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        op = input("Escolha a operação (+ - * /): ").strip()
    except Exception as e:
        print("Entrada inválida:", e)
        return

    if op == "+":
        print("Resultado:", num1 + num2)
    elif op == "-":
        print("Resultado:", num1 - num2)
    elif op == "*":
        print("Resultado:", num1 * num2)
    elif op == "/":
        if num2 == 0:
            print("Erro: divisão por zero não é permitida.")
        else:
            print("Resultado:", num1 / num2)
    else:
        print("Operação inválida!")

if __name__ == "__main__":
    calc()
