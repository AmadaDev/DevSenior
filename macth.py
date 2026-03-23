"""
preguntar al usuario un animal (perro, gato, pez)
si el animal es perro imprimir "Guau"
si el animal es gato imprimir "Miau"    
si el animal es pez imprimir "Blub"
y si el animal no es ninguno de esos imprimir "Animal no reconocido"
"""
animal = input("Elija una animal: perro, gato, pez: ")
match animal:
    case "perro":
        print("Guao")
    case "gato":
        print("miau")
    case "pez":
        print("Glup")
    case _:
        print("Animal invalido")
        