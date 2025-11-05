#Dos restaurantes se fusionan. Combina sus menús en uno solo y elimina los platos duplicados para que no aparezcan dos veces

menu_a = ["hamburguesa", "pizza", "ensalada", "sopa"]
menu_b = ["pizza", "pasta", "ensalada", "tacos"]

print(f"lista primer resataurante {menu_a}")
print(f"lista segundo resataurante {menu_b}")
print("")

Menu_Combinado=[]
Menu_Combinado.extend(menu_a)
Menu_Combinado.extend(menu_b)
print("")
print (Menu_Combinado)

Menu_funcionnado= list(set(Menu_Combinado))

print("El resultado del menu final es: ")
print(Menu_funcionnado)

print(f"Total de platos unicos son {len(Menu_funcionnado)}")