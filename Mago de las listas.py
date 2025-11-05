numeros_magicos = list(range(1, 11))
desaparecidos=[]

print(numeros_magicos)
print("OCUS POCUS! Haciendo desaparecer el ultimo  numero...")
ultimo= numeros_magicos.pop()
desaparecidos.append(ultimo)
print(numeros_magicos)
 
print("¡Bibbidi-Bobbidi-Boo! Haciendo desaparecer el primer numero: ")
primero= numeros_magicos.pop(0)
desaparecidos.append(primero)
print(numeros_magicos)

print("----------Resultado final-----------")
print(f"Los numeros que quedan: {len(numeros_magicos)} = {numeros_magicos}")
print(f"los numeros desaparecidos son: {desaparecidos}")