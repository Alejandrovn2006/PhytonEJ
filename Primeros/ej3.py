# Función presentar_persona

def presentar_persona(nombre="Usuario", edad=None, *aficiones):
    mensaje = f"{nombre}"
    if edad is not None:
        mensaje += f" tiene {edad} años"
    if aficiones:
        mensaje += " y le gusta: " + ", ".join(aficiones)
    print(mensaje)

# Pruebas de la función
presentar_persona("Ana", 25, "leer", "correr", "viajar")
presentar_persona("Luis", 30, "pintar")
presentar_persona("Sofía", 22)
presentar_persona()
