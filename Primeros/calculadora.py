
EMOJI_ERROR = "⚠️"
EMOJI_RESULT = "✅"
EMOJI_USAGE = "ℹ️"

def mostrar_ayuda():
    print(f"{EMOJI_USAGE} Uso: Ingresa dos números y un operador (+, -, * o /)")

def main():
    try:
        num1 = float(input("Introduce el primer número: "))
        operador = input("Introduce el operador (+, -, * o /): ")
        num2 = float(input("Introduce el segundo número: "))
    except ValueError:
        print(f"{EMOJI_ERROR} Los números deben ser valores numéricos.")
        mostrar_ayuda()
        return

    if operador not in ['+', '-', '*', '/']:
        print(f"{EMOJI_ERROR} Operador '{operador}' no reconocido. Usa +, -, * o /.")
        return

    if operador == '+':
        resultado = num1 + num2
    elif operador == '-':
        resultado = num1 - num2
    elif operador == '*':
        resultado = num1 * num2
    elif operador == '/':
        if num2 == 0:
            print(f"{EMOJI_ERROR} No se puede dividir entre cero.")
            return
        resultado = num1 / num2

    print(f"{EMOJI_RESULT} Resultado: {num1} {operador} {num2} = {resultado}")

if __name__ == "__main__":
    main()

