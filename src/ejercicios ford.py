# 1. crear una llsitas de ingredientes ["camote", papa", ", "queso", "huevo"]crear un programa qu recorra la lista y que termine la ejecucion cuando encuentre el ingrediente "queso"
ingredientes:list[str] = ["camote", "papa", "queso", "huevo"]
for i in ingredientes:
    if i == "queso":
        print(f"el valor de la lista es: {i}")
        print(f"el indice de la lista es: {ingredientes.index(i)}")
    
## del siguiente texto "errar es humano dijo el pato bajandose de la gallina" encontrar el error ortografico y corregir por por el correcto
texto = "errar es humano dijo el pato bajandose de la gallina"
texto_corregido = texto.replace("errar", "herrar")
print(texto_corregido)




