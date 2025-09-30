

def saludar(nombre):
    return f"Hola {nombre}!"


def calcular_imc(peso, altura):
    return peso / (altura ** 2)


def main():
    nombre = input("¿Cuál es tu nombre? ")
    peso = float(input("¿Cuál es tu peso en kg? "))
    altura = float(input("¿Cuál es tu altura en metros? "))

    saludo = saludar(nombre)
    imc = calcular_imc(peso, altura)

    print(saludo)
    print(f"Tu IMC es: {imc:.2f}")

if __name__ == "__main__":
    main()
