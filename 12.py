# Programa 12: Validador de longitud y coincidencia de contraseña
def validar_contrasena():
    clave_correcta = "Admin123"
    
    intentos = input("Ingresa la contraseña: ")

    if len(intentos) < 6:
        print("Error: La contraseña debe tener al menos 6 caracteres.\n")
    elif intentos == clave_correcta:
        print("Acceso concedido. ¡Bienvenido!\n")
    else:
        print("Acceso denegado. Contraseña incorrecta.\n")

if __name__ == "__main__":
    validar_contrasena()