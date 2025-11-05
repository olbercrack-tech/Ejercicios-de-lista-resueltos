Canciones=[]

print("añande tus canciones favoritas porfas")
for i in range(5):
    canf=input(f"ingresa solo 5 canciones a tu playlis:{i +1} ")
    Canciones.append(canf)

print(Canciones)

print("")
CNF=input("Ingrese tu cacncion favorita: ")
if CNF in Canciones:
    Canciones.remove(CNF)



Canciones.insert(0,CNF)

print(" tu plalist final es: ")
print(Canciones)