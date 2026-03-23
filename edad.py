"""edad = int(input("Ingrese su edad: "))
if edad >=18:
    print("Es Mayor de edad")

else:
    print("Es menor de edad")
    


edad = int(input())"""

"""
Escribir un programa en python que solicite al usuario un numero entre 1 y 7
si es 1 imprimir "Lunes"
si es 2 imprimir "Martes"
si es 3 imprimir "Miercoles"
si es 4 imprimir "Jueves"
si es 5 imprimir "Viernes"
si es 6 imprimir "Sabado"
si es 7 imprimir "Domingo"
y si el numero no esta entre 1 y 7 imprimir "Numero no valido"
"""
num = int(input("Ingrese un numero entre 1 y 7: "))
if num == 1:
    print("Lunes")
elif num == 2:
    print("Martes")
elif num == 3:
    print("Miercoles")
elif num == 4:
    print("Jueves")
elif num == 5:
    print("Viernes")
elif num == 6:
    print("Sabado")
elif num == 7:
    print("Domingo")
else:
    print("El numero es invalido")

