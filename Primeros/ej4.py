# Solicita nombre, edad y altura, validando edad y altura con bucles y try/except

nombre = input("¿Cuál es tu nombre? ")

while True:
    try:
        edad = int(input("¿Cuántos años tienes? "))
        break
    except ValueError:
        print("Por favor, ingresa un número entero para la edad.")

while True:
    try:
        altura = float(input("¿Cuál es tu altura en metros? "))
        break
    except ValueError:
        print("Por favor, ingresa un número válido para la altura (usa punto decimal si es necesario).")

print(f"Hola {nombre}, tienes {edad} años y mides {altura} metros.")
print(f"Tipo de nombre: {type(nombre)}")
print(f"Tipo de edad: {type(edad)}")
print(f"Tipo de altura: {type(altura)}")
