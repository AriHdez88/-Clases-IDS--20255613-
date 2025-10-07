nombre = input("ingrese su nombre: ")
print("Hola" + " " + nombre)

edad = input("ingrese su edad: ")
print(int(edad)*2)

número_1 = input("ingrese un número entero: ")
número_2 = input("ingrese otro número entero: ")
print(int(número_1) + int(número_2))

decimal = input("ingrese un número decimal: ")
print(float(decimal)/2)

nacimiento = input("ingrese su año de nacimiento: ")
año_actual = 2025
print(f"Edad actual: {int(año_actual) - int(nacimiento)} años")

precio = input("ingrese el precio del producto: $")
número_de_unidades = input("ingrese el número de unidades: ")
print(f"total a pagar: ${int(precio) * int(número_de_unidades)}")

número_entero = input("ingrese un número entero: ")
print(int(número_entero)**2)

número1 = input("ingrese un número: ")
número2 = input("ingrese otro número: ")
print(f"promedio: {(int(número1) + int(número2))/2}")

nombre_completo = input("ingrese su nombre completo: ")
edad_usuario = input("ingrese su edad: ")
print(f"Hola, {nombre_completo}. Tienes {edad_usuario} años.")
