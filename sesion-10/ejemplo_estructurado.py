def leer_productos():
    lista = []
    archivo = open("productos.txt", "r", encoding="UTF-8")
    lineas = archivo.readlines()
    for l in lineas:
        l = l.strip() # elimina caracteres (invisibles) indeseados
        producto = l.split(";") # convierte una cadena en una lista de palabras
        producto[1] = int(producto[1]) # convierte la segunda columna (precio) a entero
        lista.append(producto)
    archivo.close()
    return lista

def guardar_productos():
    archivo = open("productos.txt", "w", encoding="UTF-8")
    for p in lista_productos:
        archivo.write(f"{p[0]} {p[1]}\n")
    archivo.close()


lista_productos = leer_productos()

while True:
    print(lista_productos)
    respuesta = input("Desea ingresar un producto? (s/n): ")
    if respuesta == "s":
        nombre = input("Nombre? ")
        precio = int(input("Precio? "))
        lista_productos.append([nombre, precio])
    else:
        guardar_productos()
        break
