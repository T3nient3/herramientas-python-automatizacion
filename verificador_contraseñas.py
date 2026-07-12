def verificar_contraseña(password):
    puntos = 0
    razones = []

    if len(password) >= 8:
        puntos += 1
    else:
        razones.append("Debe tener al menos 8 caracteres")

    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_numero = False
    tiene_simbolo = False
    simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    for letra in password:
        if letra.isupper():
            tiene_mayuscula = True
        if letra.islower():
            tiene_minuscula = True
        if letra.isdigit():
            tiene_numero = True
        if letra in simbolos:
            tiene_simbolo = True

    if tiene_mayuscula:
        puntos += 1
    else:
        razones.append("Debe incluir al menos una mayúscula")

    if tiene_minuscula:
        puntos += 1
    else:
        razones.append("Debe incluir al menos una minúscula")

    if tiene_numero:
        puntos += 1
    else:
        razones.append("Debe incluir al menos un número")

    if tiene_simbolo:
        puntos += 1
    else:
        razones.append("Debe incluir al menos un símbolo (ej: !@#$)")

    return puntos, razones


password = input("Ingresa una contraseña para evaluar: ")
puntos, razones = verificar_contraseña(password)

print(f"\nPuntaje: {puntos}/5")

if puntos == 5:
    print("Contraseña MUY SEGURA")
elif puntos >= 3:
    print("Contraseña ACEPTABLE, pero podría mejorar")
else:
    print("Contraseña DÉBIL")

if razones:
    print("\nPara mejorarla:")
    for razon in razones:
        print(f"- {razon}")