# Solicita una lista de números separados por coma, calcula suma, promedio, máximo y mínimo

entrada = input("Introduce una lista de números separados por coma: ")

# Convertir la entrada a lista de enteros
numeros = [int(x.strip()) for x in entrada.split(',')]

suma = sum(numeros)
promedio = sum(numeros) / len(numeros)
maximo = max(numeros)
minimo = min(numeros)

print(f"La suma es {suma}, el promedio es {promedio}, el máximo {maximo}, el mínimo {minimo}")
