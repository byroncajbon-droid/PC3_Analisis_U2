#Byron Bolaj
#Condicionales en Python
# Programa para evaluar la seguridad de una contraseña
# Solicitamos la contraseña
contraseña = input("Introduce una contraseña para evaluación: ")

# Calculamos la longitud de la contraseña
longitud = len(contraseña)

# Verificamos si contiene números
contiene_numeros = any(char. isdigit() for char in contraseña)

# Verificamos si contiene mayúsculas
contiene_mayusculas = any(char.isupper() for char in contraseña)

# Evaluamos la seguridad de la contraseña
if longitud >= 12 and contiene_numeros and contiene_mayusculas:
    print("Contraseña fuerte.")
elif longitud >= 8 and (contiene_numeros or contiene_mayusculas) :
    print("Contrasena moderada. Recomendado mejorar.")
else:
    print("Contraseña débil. Cambiar inmediatamente. ")
# Mostramos detalles
print("Longitud de la contraseña:", longitud)
print("¿Contiene números ?: ", contiene_numeros)
print("¿Contiene mayusculas? :", contiene_mayusculas)