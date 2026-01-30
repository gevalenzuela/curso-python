# Las estructuras de datos (listas, diccionarios, listas de listas) soportan 
# datos en memoria mientras el programa está en ejecución
# Los archivos permiten que los datos persistan

# stream representa un objeto que contiene el flujo de caracteres E/S (archivo)
# modos de apertura: "r" (solo lectura, por defecto), "w" (reemplazo), "a" (agregar)
stream = open("archivo_simple.txt", encoding="UTF-8")
texto = stream.read() # leer el archivo completo considerando texto no estructurado
print(texto)
stream.close()

# modo w: sobreescriben los cambios
stream = open("archivo_simple.txt", "w", encoding="UTF-8")
stream.write("hola caracola!\n")
stream.close()

# modo a: agregan al final los cambios
stream = open("archivo_simple.txt", "a", encoding="UTF-8")
stream.write("hola mundo!\n")
stream.write("adiós mundo cruel!\n")
stream.close()

stream = open("archivo_simple.txt", encoding="UTF-8")
lineas = stream.readlines() # lee el archivo y retorna una lista de string (líneas)
for linea_individual in lineas:
    print(linea_individual)
stream.close()