texto:str="hola mundo "
for letra in texto:
    print(letra)

# crea un programa que recora  un texto y que termine la ejecucuioon cuandob encumntra la ltra a 
texto:str="holis de donde eres y a donde vas "
for l in texto:
    print(l)
    if l == "a":
        break
    print(l)

## 1. deseamos mostrar los numeros del 0 al 5 con funcion range 

for numero in range(6):
    print(numero)
    print("--------------------------------")
## deseamos probar el rango de 2 a 6
for numero in range (2,7):
    print(numero) 
    print("--------------------------------")  
## mostrar los numeros pares que existe entre 1 y 10
for pares in range (2,11,2):
    print(pares)

