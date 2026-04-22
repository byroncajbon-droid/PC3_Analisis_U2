#Byron Bolaj
#Condicionales en Python
# Programa para diagnóstico rápido de computadora
#Solicitamos al usuario si la computadora enciende
encendido = input("¿La computadora enciende? (si/no) : ")

# Solicitamos si escucha algún pitido al encender
pitido = input("¿Escuchas algún pitido al encender? (si/no) : ")

# Solicitamos si el monitor muestra imagen
imagen = input("¿El monitor muestra imagen? (si/no): ")

# Evaluamos si la computadora no enciende
if encendido == "no":
    print("Diagnóstico: Verificar conexión eléctrica o fuente de poder.")
# Si enciende

else:
# Evaluamos si hay pitidos
    if pitido == "si":
        print("Diagnóstico: Problema de hardware detectado (memoria RAM, tarjeta madre) .")
    else:
# Evaluamos si hay imagen
        if imagen == "no":
            print("Diagnóstico: Revisar conexión del monitor o tarjeta de video.")
        else:
            print("Diagnóstico: La computadora parece encender correctamente.")