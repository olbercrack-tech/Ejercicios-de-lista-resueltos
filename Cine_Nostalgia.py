#Tienes películas con años de estreno. Ordénalas cronológicamente y luego "ve" (elimina) las 3 más antiguas una por una.

peliculas = [
    (" Matrix", 1999),
    ("Inception", 2010),
    ("Titanic", 1997),
    ("Avatar", 2009)
]

print(peliculas)
print("")
print("")

Pelicula_ordena= sorted(peliculas,key=lambda x: x[1])

print("Estan son las peliculas de las mas antigua hasta la mas vieja: ")
for pelicula in Pelicula_ordena:
    print(pelicula)
    print("")

Pelicula_ordena.pop(0)
for pelicula in Pelicula_ordena:
    print(pelicula)
print("")

Pelicula_ordena.pop(0)
for pelicula in Pelicula_ordena:
    print(pelicula)
print("")

Pelicula_ordena.pop(0)
for pelicula in Pelicula_ordena:
    print(pelicula)
print("")
