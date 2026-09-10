## **Ejercicio CONTROL_ACCESO:** Control de Acceso con Intentos (Bucle while y break)
#Escribe un programa que simule el acceso a una cuenta personal mediante una contraseña previamente definida (por ejemplo, "python123").
#- #El usuario tiene un máximo de 3 intentos para ingresar la clave correcta.
#- Si ingresa la contraseña correcta, el programa debe mostrar "Acceso concedido" y terminar inmediatamente con break.
#- Si se equivoca, debe mostrar cuántos intentos le quedan.
#- Si agota los 3 intentos sin éxito, debe imprimir "Cuenta bloqueada por seguridad".

clave_correcta = "ella no te ama "
intentos = 3
while intentos > 0:
    clave_ingresada = input("Ingrese la contraseña correcta o se bloqueará la cuenta ")
    if clave_ingresada == clave_correcta:
        print("Acceso por esta vez concedido")
        break
    else:
        intentos -= 1
        if intentos > 0:
            print(f"Contraseña incorrecta. Te quedan {intentos} intentos.")
        else:
            print("Cuenta bloqueada por gil")
