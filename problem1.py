def longitud_valida(contraseña):
    """Verifica si la contraseña tiene entre 8 y 20 caracteres."""
    return 8 <= len(contraseña) <= 20

def tiene_mayuscula(contraseña):
    """Verifica si la contraseña tiene al menos una mayúscula."""
    return any(c.isupper() for c in contraseña)

def tiene_minuscula(contraseña):
    """Verifica si la contraseña tiene al menos una minúscula."""
    return any(c.islower() for c in contraseña)

def tiene_numero(contraseña):
    """Verifica si la contraseña tiene al menos un número."""
    return any(c.isdigit() for c in contraseña)

def tiene_especial(contraseña):
    """Verifica si la contraseña tiene al menos un carácter especial: !@#$%^&*"""
    caracteres_especiales = "!@#$%^&*"
    return any(c in caracteres_especiales for c in contraseña)

def validar_contraseña(contraseña):
    """Valida la contraseña según todos los criterios y devuelve (valida, errores)."""
    errores = []
    if not longitud_valida(contraseña):
        errores.append("La contraseña debe tener entre 8 y 20 caracteres.")
    if not tiene_mayuscula(contraseña):
        errores.append("La contraseña debe tener al menos una mayúscula.")
    if not tiene_minuscula(contraseña):
        errores.append("La contraseña debe tener al menos una minúscula.")
    if not tiene_numero(contraseña):
        errores.append("La contraseña debe tener al menos un número.")
    if not tiene_especial(contraseña):
        errores.append("La contraseña debe tener al menos un carácter especial (!@#$%^&*).")
    valida = len(errores) == 0
    return valida, errores

def main():
    """Pide contraseñas al usuario hasta que sea válida."""
    while True:
        contraseña = input("Ingresa una contraseña: ")
        valida, errores = validar_contraseña(contraseña)
        if valida:
            print("¡Contraseña válida!")
            break
        else:
            print("Contraseña inválida. Razones:")
            for error in errores:
                print(f"- {error}")

if __name__ == "__main__":
    main()
