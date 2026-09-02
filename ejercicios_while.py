## crear un propgrama de logib que mientras que la persona no ponga lel usario corercto/contraseña le siga pidiendoesainformacion si el usuario/contraseña son correecctos entonces darle el mensaje de bienvenida y salir del programausuario_correcto = "admin"


usuario_correcto = "admin"
contraseña_correcta = "1234"

usuario = ""
contraseña = ""

while usuario != usuario_correcto or contraseña != contraseña_correcta:
    usuario = input("Ingrese su usuario: ")
    contraseña = input("Ingrese su contraseña: ")

print("¡Bienvenido al sistema!")


