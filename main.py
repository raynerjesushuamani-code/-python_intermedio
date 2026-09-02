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
