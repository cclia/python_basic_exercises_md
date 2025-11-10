###
# EJERCICIOS
###

# Ejercicio 1: Determinar el mayor de dos números
# Pide al usuario que introduzca dos números y muestra un mensaje
# indicando cuál es mayor o si son iguales
print("\nEjercicio 1::")
num_1 = int(input("Inserte el primer numero::"))
num_2 = int(input("Inserte el segundo numero::"))

if num_1 > num_2:
    print("El primer numero es mayor que el segundo")
else:
    print("El segundo numero es mayor que el segundo")

# Ejercicio 2: Calculadora simple
# Pide al usuario dos números y una operación (+, -, *, /)
# Realiza la operación y muestra el resultado (maneja la división entre zero)
print("\nEjercicio 2::")
num_1 = int(input("Inserte el primer numero::"))
num_2 = int(input("Inserte el segundo numero::"))
operacion = input("Ingrese la operacion a realizar (+, -, *, /)::")
if operacion == '+':
    print(f"El resultado es:: {num_1 + num_2}")
elif operacion == '-':
    print(f"El resultado es:: {num_1 - num_2}")
elif operacion == '*':
    print(f"El resultado es:: {num_1 * num_2}")
else:
    print(f"El resultado es:: {num_1 / num_2}")

# Ejercicio 3: Año bisiesto
# Pide al usuario que introduzca un año y determina si es bisiesto.
# Un año es bisiesto si es divisible por 4, excepto si es divisible por 100 pero no por 400.
print("\nEjercicio 3::")
year = int(input("Ingrese un año::\n"))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Es biciesto!")
else:
    print("No es biciesto")

# Ejercicio 4: Categorizar edades
# Pide al usuario que introduzca una edad y la clasifique en:
# - Bebé (0-2 años)
# - Niño (3-12 años)
# - Adolescente (13-17 años)
# - Adulto (18-64 años)
# - Adulto mayor (65 años o más)
print("\nEjercicio 4:")
edad = int(input("Ingrese una edad::\n"))
if edad < 3:
    print(f"La edad {edad}, se clasifica como Bebé")    
elif edad < 13:
    print(f"La edad {edad}, se clasifica como Niño")
elif edad < 18:
    print(f"La edad {edad}, se clasifica como Adolecente")
elif edad < 64:
    print(f"La edad {edad}, se clasifica como Adulto")
else:
    print(f"La edad {edad}, se clasifica como Adulto Mayor")