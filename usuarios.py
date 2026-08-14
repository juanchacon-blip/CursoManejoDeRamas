cuantos = int(input("cuantos va a crear: "))

usuarios = []
for i in range (cuantos):
    nombre = input("Inserte su nombre: ")
    usuarios.append(nombre)
print(usuarios)