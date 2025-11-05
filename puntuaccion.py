puntuacion=[50,100.75,100,90,100,85,100]
contador= 0
for pts in puntuacion:
    if pts== 100:
        contador+=1
for i,pts in enumerate(puntuacion):
    if pts == 100:
        primeravez= i+1
        break
print(f" feliciades  hisicte una puntuacion de 100pts {contador} veces. la primera vez fue en la ronda {primeravez}")