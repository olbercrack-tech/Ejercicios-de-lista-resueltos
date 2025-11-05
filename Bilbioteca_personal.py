#Organiza una lista de libros por número de páginas, del más corto al más largo.

libros = [
    {"titulo": "El Hobbit", "paginas": 310},
    {"titulo": "1984", "paginas": 328},
    {"titulo": "El Principito", "paginas": 96}
]

Ordena=sorted(libros,key=lambda  x: x["paginas"])
print("")
print("Libros ordenados por paginas: ")
for Libros in Ordena:
    print(f"{Libros["titulo"]},{Libros["paginas"]} paginas)")
