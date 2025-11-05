import random

# Simular 20 lanzamientos de dados
lanzamientos = []
for i in range(20):
    dado= random.randint(1,6)
    lanzamientos.append(dado)

    print("lanzamientos", lanzamientos)

    for numero in range(1,7):
        veces= lanzamientos.count(numero)

        print(f"Numeros {numero}: {veces} veces")