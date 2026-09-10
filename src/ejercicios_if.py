"""
1. escriba unprograma que acepte la pocion de dos jugadores en piedra-papel
- entraad: persona1=piedra,presonas2=papel
- salida: gana persona2, papel envuelve piedra

2. escriba un programa que acepte 3 numeros y calcule el minimo
-entrada:7,4,8
-salida: 4
"""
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
