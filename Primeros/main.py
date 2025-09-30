import sys

def main():
    # sys.argv es una lista con los argumentos de la línea de comandos
    # El primer elemento (posición 0) es siempre el nombre del archivo
    print("Argumentos recibidos:", sys.argv)

    if len(sys.argv) > 3:
        nombre = sys.argv[1]
        edad = sys.argv[2]
        ciudad = sys.argv[3]
        print(f"Hola, {nombre} 👋. Tienes {edad} años y vives en {ciudad}.")
    elif len(sys.argv) > 1:
        nombre = sys.argv[1]
        print(f"Hola, {nombre} 👋")
    else:
        print("No se proporcionó ningún argumento")

if __name__ == "__main__":
    main()
