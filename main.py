#este es un comentario

'''
comentario 1
comentario 2
comentario 3
'''

nombre = "Carla Pernalete"
edad = 33
altura = 1.60
vivo = True
'''
print(nombre)
print(type(nombre))
print(edad)
print(type(edad))
print(altura)
print(type(altura))
print(vivo)
print(type(vivo))
'''

#almacenar informacion de la consola
nombre2 = input("Escribe tu nombre: ")
print(nombre2)
print(type(nombre2))
edad2 = int( input("Escribe tu edad: "))
print(edad2)
print(edad2+2)
altura2 = float( input("Escribe tu altura: "))
print(type(altura2))
vivo2 = bool( input("esta vivo? "))
print(vivo2)
'''cadena donde se muestra la informacion general del cliente
variables
nombre2(str): entrada de consola del nombre del cliente
edad2(int) Entrada de consola edad cliente
'''
print("Hola",nombre2, "tienes", edad2, "años")

