temperatura:float=40.0
if temperatura > 20:
    print("alta tempeartura")


temp:int=20
if temp <30:
    if temp<10:
        print("nivel azul mucho frio")
    else:
        print("nivel normal")
else:
    if temp<30:
        print("nivel naranja")
    else:
        print("nivel rojo")


persona1 = input("Persona 1: ")
persona2 = input("Persona 2: ")

if persona1 == persona2:
    print("Empate")
elif persona1 == "piedra" and persona2 == "papel":
    print("Gana persona 2, papel envuelve piedra")
elif persona1 == "papel" and persona2 == "tijera":
    print("Gana persona 2, tijera corta papel")
elif persona1 == "tijera" and persona2 == "piedra":
    print("Gana persona 2, piedra aplasta tijera")
else:
    print("Gana persona 1")

num1 = int(input("Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))
num3 = int(input("Ingrese el tercer número: "))

minimo = num1

if num2 < minimo:
    minimo = num2

if num3 < minimo:
    minimo = num3

print("El mínimo es:", minimo)

