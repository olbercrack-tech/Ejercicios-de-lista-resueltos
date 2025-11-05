#Simula una carrera donde los atletas pueden adelantarse. Modifica el orden según: Bruno adelanta 2 posiciones, Diana adelanta 1 posición.

atletas = ["Ana", "Bruno", "Carlos", "Diana", "Elena"]
print("estos son los atletas: ")
for atle in atletas:
    print(atle)


Bruno= atletas.index("Bruno")
atleta= atletas.pop(Bruno)
atletas.insert(Bruno - 1,atleta)
print("Bruno adelanta 2 posiciones: ",atletas)

Diana= atletas.index("Diana")
atleta= atletas.pop(Diana)
atletas.insert(Diana - 1,atleta)
print("Diana adalenta una posicion:",atletas)

print("--------Podio---------")
print("Bruno")
print("Ana")
print("Diana")