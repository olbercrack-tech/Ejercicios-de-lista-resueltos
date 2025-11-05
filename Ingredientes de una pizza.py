#tienes una lista de ingredientes de una pizza.agrego 3 ingredientes mas elimina las anchoas y muestra el resultado final

Ingredientes=["queso","tomate","anchoas", "jamon"]

Ingredientes.remove("anchoas" )
print(Ingredientes)

print("Ingrese mas  ingredientes a la pizza:")
for i in range(3):
    nuevo_ingrediente=input("ingresa los nuevo ingredientes:")
    Ingredientes.append(nuevo_ingrediente)

print("tu pedidio esta listo")
print("los ingrdientes de tu pizza fueron",Ingredientes)

print("las anchos se las comio el perro")



