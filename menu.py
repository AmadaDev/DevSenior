menu = """
Restaurante el Buen Sabor
1. Hamburguesa - $20.000
2. Pizza - $15.000
3. Ensalada - $4.500
4. Salchipapa - $8.000
5. Perro Caliente - $12.000
6. Salir
"""
print(menu)
total += 0
totalHamburgues += 0
totalPizza += 0
totalEnsalada += 0
totalSalchipapa += 0
totalPerroCaliente += 0
opcion = 0
while opcion != 6:
    opcion = int(input("Ingrese una opción del menú: "))
    if opcion == 1:
        print("Has elegido Hamburguesa")
        totalHamburguesa += 20000
    elif opcion == 2:
        print("Has elegido Pizza")
        totalPizza += 15000
    elif opcion == 3:
        print("Has elegido Ensalada")
        totalEnsalada += 4500
    elif opcion == 4:
        print("Has elegido Salchipapa")
        totalSalchipapa += 8000
    elif opcion == 5:
        print("Has elegido Perro Caliente")
        totalPerroCaliente += 12000
    elif opcion == 6:
        print("Gracias por visitar el Restaurante el Buen Sabor. ¡Hasta luego!")
        break
    else:
        print("Por favor no se vaya sin pagar, ", total)
        
    print(menu)