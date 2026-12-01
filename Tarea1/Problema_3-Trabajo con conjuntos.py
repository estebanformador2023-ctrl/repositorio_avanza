def analizar_conjuntos_listas(lista1, lista2):
    """
    Recibe dos listas de enteros, las convierte en conjuntos y calcula 
    la intersección, la unión y la diferencia simétrica.
    """
    # 1. OBLIGATORIO: Convertir las listas de entrada en conjuntos (sets)
    conjunto1 = set(lista1)
    conjunto2 = set(lista2)
    
    # 2. Calcular la intersección (elementos comunes)
    interseccion = conjunto1.intersection(conjunto2) # También se puede usar: conjunto1 & conjunto2
    
    # 3. Calcular la unión (todos los elementos sin duplicados)
    union = conjunto1.union(conjunto2) # También se puede usar: conjunto1 | conjunto2
    
    # 4. Calcular la diferencia simétrica (elementos en uno u otro, pero no en ambos)
    diferencia_simetrica = conjunto1.symmetric_difference(conjunto2) # También: conjunto1 ^ conjunto2
    
    # Creamos el diccionario con los resultados (convertidos a lista opcionalmente para mejor visualización)
    resultado = {
        "interseccion": list(interseccion),
        "union": list(union),
        "diferencia_simetrica": list(diferencia_simetrica)
    }
    return resultado

# --- Programa de prueba ---
if __name__ == "__main__":
    l1 = [1, 2, 3, 4, 5]
    l2 = [4, 5, 6, 7, 8]
    
    resultados = analizar_conjuntos_listas(l1, l2)
    print("Resultados del análisis de conjuntos:")
    print(f"  - Intersección: {resultados['interseccion']}")
    print(f"  - Unión: {resultados['union']}")
    print(f"  - Diferencia simétrica: {resultados['diferencia_simetrica']}")
