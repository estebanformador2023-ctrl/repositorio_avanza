import string
def contar_palabras_en_fichero(lista_palabras, ruta_fichero):
    """
    Recibe una lista de palabras y la ruta de un fichero, y devuelve un diccionario ordenado alfabéticamente con la frecuencia de dichas palabras.
    """
    try:
        # Abrir y leer el contenido del fichero
        with open(ruta_fichero, 'r', encoding='utf-8') as archivo:
            contenido = archivo.read()
        except FileNotFoundError:
        print(f"Error: No se ha encontrado el fichero en la ruta '{ruta_fichero}'.")
        return {}

    # 1. Convertir todo a minúsculas y eliminar signos de puntuación
    contenido = contenido.lower()
    tabla_puntuacion = str.maketrans('', '', string.punctuation)
    contenido_limpio = contenido.translate(tabla_puntuacion)
    
    # Separar el texto en una lista de palabras
    palabras_fichero = contenido_limpio.split()

    # 2. Construir el diccionario con las frecuencias
    frecuencias = {}
    for palabra in lista_palabras:
        palabra_limpia = palabra.lower().translate(tabla_puntuacion)
        # Contamos cuántas veces aparece cada palabra de la lista en el texto
        frecuencias[palabra_limpia] = palabras_fichero.count(palabra_limpia)

    # 3. Ordenar el diccionario alfabéticamente por la clave (la palabra)
    diccionario_ordenado = dict(sorted(frecuencias.items()))
    return diccionario_ordenado



# --- Programa de prueba ---
if __name__ == "__main__":
    # Creamos un archivo de texto de ejemplo para la prueba
    ruta_prueba = "texto_prueba.txt"
    texto_ejemplo = "¡Hola, mundo! Esto es una prueba de texto. Hola de nuevo, Python es genial para hacer pruebas."
    
    with open(ruta_prueba, 'w', encoding='utf-8') as f:
        f.write(texto_ejemplo)

    # Lista de palabras a buscar en el fichero
    palabras_a_buscar = ["hola", "prueba", "python", "java", "texto"]

    # Ejecutamos la función
    resultado = contar_palabras_en_fichero(palabras_a_buscar, ruta_prueba)

    # Mostramos los resultados
    print("Resultados de la búsqueda (ordenados alfabéticamente):")
    for palabra, frecuencia in resultado.items():
        print(f"  - '{palabra}': {frecuencia} vez/veces")
