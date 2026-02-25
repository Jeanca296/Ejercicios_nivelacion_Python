# PASO 1: Inicializamos la variable con 150
espacio_libre_gb = 150 

# PASO 2: Sobrescribimos la variable con lo que el usuario ingrese
# Al hacer esto, el 150 se borra y se guarda el nuevo número
espacio_libre_gb = int(input("Ingrese qué cantidad de espacio libre tiene el disco en Gigas: "))

# PASO 3: Evaluamos el valor que el usuario ingresó
if espacio_libre_gb < 10:  
    print("¡Alerta! El espacio libre en disco es crítico. Requiere limpieza urgente.")

# Usamos 'and' para verificar que esté en el rango de 10 a 50 inclusive
elif espacio_libre_gb >= 10 and espacio_libre_gb <= 50:
    print("Advertencia: El espacio libre en disco es bajo. Considere realizar una revisión.")

else:
    print("El espacio libre en disco es adecuado.")