# control de flujo
## condicionales 
### la sentencia if
esta sentencia al igual que otros lengujes der programacion en su escritura debemos añadir una 'expresion de comparacion' terminando en ':'
```python
temperatura:float=40.0
if temperatura > 20:
    print("alta tempeartura")
```
en este caso solo se elcuta el bloque `if` si la condicion es verdadera,praa controlar si la condicion es `falsa`debemos usar la sentencia `else`.

```python

temp:int=40
if temp>35:
    print("temperatura alta")
else
    print("temperatura normal")   
```
podriamos tener muchas condiconales, lo que se llamaria tecnicamente **condiciones anidadas**:
```python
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
```
python ofrece  una mejora en la escritura de condiciones anidadas ,  paar ello podemos uar la sentencia `elif`. 
```python
temp:int=20
if temp <30:
    if temp<10:
        print("nivel azul mucho frio")
    else:
        print("nivel normal")
elif temp<30:
        print("nivel naranja")
    else:
        print("nivel rojo")
```
### sentencia match-case
esta es una nueva sentencia condicional similar a los if anidados:
```python
vocal:str="a"
match vocal:
    case "a":
        print("es una vocal)
    case "e":
        print("es una vocal)
    case "i":
        print("es una vocal)
    case "o":
        print("es una vocal)
    case "u":
        print("es una vocal)
            
```
una manera mas corta es 
```python
vocal:str=imput("ingrese una letra: ")
match vocal:
    case "a"| "e" | "i"| "o" | "u" :
        print("es una vocal")
        case_:
        print("es una consonante")
```
## bucles
### la sentencia while es el primer mecanimo que existe en python para repetir instrucciones .
la semantica tras estas sentencia es `mientras se cumpla la condicion has algo`
ejemlo:
```python
salir:str="N"
while salir=="N":
    print("hola quetal como etas ")
    salir=input("deseas salir(S/N): ")
print("Adios")
```

se puede cortar la ejecucion sde u while`while` haciendo uso del `break`:
```python
## usando while cree un programa que me de una pregunta paar responder y que solo tengo 3 oportunidades para dar ccon 
respuesta_correcta = "evelin"
intentos = 0

while intentos < 3:
    respuesta = input("como se llama ella ")

    if respuesta == respuesta_correcta:
        print("Correcto ")
        break
    else:
        intentos += 1
        print("Respuesta incorrecta.")

        if intentos < 3:
            print("Te quedan", 3 - intentos, "oportunidades.")

if intentos == 3:
    print("Se acabaron tus oportunidades.")
    print("La respuesta correcta era:", respuesta_correcta)
```
