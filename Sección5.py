palabra = "Python"
print(palabra[0])
print(palabra[0:3])
print(palabra[4:6])

frase = "Aprender Python es divertido"
print(frase[9:15:1])

palabra = input("Ingrese una palabra: ")
print(len(str(palabra)))

palabra = input("Ingrese una palabra: ")
print(f"{min(palabra)} {max(palabra)}") #con palabras con letras repetidas no me funciona

codigo = "ABC1234XYZ"
print(codigo[3:7:1])

nombre = "Juan Pérez"
print(nombre[5:11:1])