
#Tienes una lista con elementos duplicados y valores None. Crea una versión limpia sin duplicados ni valores nulos.

lista_sucia = [1, 2, None, 3, 2, 4, None, 1, 5, 3]

print("lista original(Lista sucia: ")
print(lista_sucia)

print(f"Elementos: ",len(lista_sucia))


lista_sin_none = [x for x in lista_sucia if x is not None]
lista_limpia = list(set(lista_sin_none))

print("lista ha sido limpiada:")
print(lista_limpia)
print("Elementos",len(lista_limpia))