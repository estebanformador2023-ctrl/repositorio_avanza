def limpiar_lista(numeros):
    # 1. Eliminar negativos
    sin_negativos = [n for n in numeros if n >= 0]

    # 2. Eliminar repetidos
    sin_repetidos = list(set(sin_negativos))

    # 3. Ordenar de menor a mayor
    sin_repetidos.sort()

    return sin_repetidos
