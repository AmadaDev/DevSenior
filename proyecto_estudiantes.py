#Paso 1
def registrar_estudiante():
    print("\n===== REGISTRAR ESTUDIANTE =====")
    
    while True:
        nombre = input("Ingrese el nombre del estudiante: ").strip().title()
    
        if nombre.replace(" ", "").isalpha():
            break
        else:
            print("Dato inválido. Solo se permiten letras.")
    
    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if 0 < edad < 100:
                break
            else:
                print(f"La edad ingresada es invalida {edad}")
        except:
            print("Ingrese un número válido.")
    
    
# Función para validar notas de los estudiantes
    def pedir_nota(num):
        while True:
            try:
                nota = float(input(f"Ingrese la nota {num}: "))
                if 0 <= nota <= 5:
                    return round(nota, 2)
                else:
                    print("Nota inválida. Debe estar entre 0 y 5.")
            except ValueError:
                print("Ingrese un número válido.")
    
    nota1 = pedir_nota(1)
    nota2 = pedir_nota(2)
    nota3 = pedir_nota(3)

    return nombre, edad, nota1, nota2, nota3

#Paso 2
def calcular_promedio(n1, n2, n3):
    return round((n1 + n2 + n3) / 3, 2)


#Paso 3
def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif 3.0 <= promedio < 4.0:
        return "En recuperación"
    else:
        return "Reprobado"


#Munu principal

estudiantes = []

while True:
    print("\n===== SISTEMA DE GESTIÓN DE ESTUDIANTES =====")
    print("1. Registrar estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":
            nombre, edad, n1, n2, n3 = registrar_estudiante()
            
            promedio = calcular_promedio(n1, n2, n3)
            estado = evaluar_estado(promedio)
            
            estudiantes.append({
                "nombre": nombre,
                "edad": edad,
                "promedio": promedio,
                "estado": estado
            })

            print("\n===== RESULTADO DEL ESTUDIANTE =====")
            print(f"Nombre: {nombre}")
            print(f"Edad: {edad}")
            print(f"Nota 1: {n1}")
            print(f"Nota 2: {n2}")
            print(f"Nota 3: {n3}")
            print(f"Promedio: {promedio}")
            print(f"Estado académico: {estado}")

        case "2":
            print("\n===== LISTADO DE ESTUDIANTES =====")

            if len(estudiantes) == 0:
                print("No hay estudiantes registrados.")
            else:
                for i, estudiante in enumerate(estudiantes, start=1):
                    print(f"{i}. {estudiante['nombre']} - Edad: {estudiante['edad']} - "
                        f"Promedio: {estudiante['promedio']} - Estado: {estudiante['estado']}")
                    
 #En esta parte se hace el promedio de todos los estudiantes y cuantos estan registrados                
                promedio_general = round(sum(estudiante["promedio"] for estudiante in estudiantes) / len (estudiantes),2)
                print(f"\nTotal de estudiantes registrados: {len(estudiantes)}")
                print(f"Promedio general del grupo: {promedio_general}")
        case "3":
            print("Saliendo del sistema...")
            break

        case _:
            print("Opción inválida.")