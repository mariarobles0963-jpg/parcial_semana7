import re

def obtener_texto():
    while True:
        texto = input("Ingresa un texto para analizar: ").strip()
        if texto:
            return texto
        else:
            print("El texto no puede estar vacío. Inténtalo de nuevo.")

def total_caracteres(texto):
    return len(texto)

def total_palabras(texto):
    palabras = texto.split()
    return len(palabras)

def total_oraciones(texto):
    # Separar por . ! ? seguido opcionalmente de espacios
    oraciones = re.split(r'[.!?]+', texto)
    # Filtrar oraciones vacías
    oraciones = [o.strip() for o in oraciones if o.strip()]
    return len(oraciones)

def palabra_mas_larga(texto):
    palabras = texto.split()
    if not palabras:
        return None
    return max(palabras, key=len)

def palabra_mas_corta(texto):
    palabras = [p for p in texto.split() if p]  # Filtrar palabras vacías
    if not palabras:
        return None
    return min(palabras, key=len)

def numero_vocales(texto):
    vocales = 'aeiouAEIOU'
    return sum(1 for c in texto if c in vocales)

def numero_consonantes(texto):
    vocales = 'aeiouAEIOU'
    return sum(1 for c in texto if c.isalpha() and c not in vocales)

def main():
    texto = obtener_texto()

    print("\n--- Estadísticas del Texto ---")
    print(f"Total de caracteres: {total_caracteres(texto)}")
    print(f"Total de palabras: {total_palabras(texto)}")
    print(f"Total de oraciones: {total_oraciones(texto)}")

    larga = palabra_mas_larga(texto)
    if larga:
        print(f"Palabra más larga: '{larga}' (longitud: {len(larga)})")
    else:
        print("Palabra más larga: No hay palabras")

    corta = palabra_mas_corta(texto)
    if corta:
        print(f"Palabra más corta: '{corta}' (longitud: {len(corta)})")
    else:
        print("Palabra más corta: No hay palabras")

    print(f"Número de vocales: {numero_vocales(texto)}")
    print(f"Número de consonantes: {numero_consonantes(texto)}")

if __name__ == "__main__":
    main()