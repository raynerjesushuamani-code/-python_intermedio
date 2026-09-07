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
### la sentencia for 
pythopn permite recorrer aquellos tipos de datos que sean **iterables**, listas y diccionarios, lgunos ejemplos de tipos de datos que èr,iten ser iterados son: las cadenas de texto listas,ficheros.
```python
nombre:=str"gargamel" # string,texto.caderna de texto
amigos:list[str]=['pepe','lucho','juan'] # lista de texto 
alumno:dict[str:|str]={
    "dni":54346347524763576
    "nombre":"juncito"
    # diccionario
}
```
a continuacion planteamos un ejemplo en el qeu vamos a recorrer una cadena de texto:
```python
texto:str="hola mundo "
for letra in texto:
    print(letra)
```
la calve para entender el ejercicio es daqrse cuenta que el bucle va tomando en cada iteracon cada uno de los elementos de la variable en el ejemplo `letra` va tomando cada una de las letras que tiene  `rexro` .la variable letrs para tomar cualquier nombre
**romper un bucle for**
al igual que while para romper o terminar un bucle `for` debemos usar `break`.
 *ojo* para realizar la rotura se deeb cimlior una condicional 
 ```python
  crea un programa que recora  un texto y que termine la ejecucuioon cuandob encumntra la ltra a 
texto:str="holis de donde eres y a donde vas "
for l in texto:
    print(l)
    if l == "a":
        break
    print(l)
```

**secuencias de numeros**
es muy habitual hacer uso de secuencias en bucles , python
aporta una funcion para realizar  la seuencia de numeros `range()` esta funcion retorna  flujo de numeros en el rango especificado 
su estructura es la siguiente 

la funcion range puede resivir hasta tre paarmetros posicionales 
- `start`s e opcional y tine valor por defceto '0' 
- `stop` es *obligatorio* este valor llega a 1 menos que el valro asignado
- `step` rd *opcional* y tiene valor pot defecto `1` es el salto y increneta en 1 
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

 se sueel utilazar nombre de variables, 'i,'j,k' para lo qeus e denmibna contadores o las variables qeu van despeus del 'ford' 