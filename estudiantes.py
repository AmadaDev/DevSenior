
#paso 1
def registrar_estudiante():
    print("===== SISTEMAS DE ESTUDIANTES =====")
    nombre =input("Ingrese el nombre del estudiante: ")
    while True:
        edad = int(input("Ingrese la edad: "))
        if edad > 0 and edad < 100:
            break
        else:
            print(f"La edad ingresada {edad} es invalida")
            
    
    nota1 = float(input("Ingrese la nota 1:"))
    nota2 = float(input("Ingrese la nota 2:"))
    nota3 = float(input("Ingrese la nota 3:"))
#falta condicional para que las notas esten entre 0 y 5 y ponerle limite de decimales
#falta ponerle que la edad sea mayor a 0 y menor a 100
#Debe retornar los datos.

#paso 2
    def calcular_promedio(n1, n2, n3):
            promedio = (nota1 + nota2 + nota3) / 3
            return promedio
    
#paso 3
def evaluar_estado(promedio):
    promedio = (nota1 + nota2 + nota3) / 3
    if promedio >= 4.0:
        return("Aprobado")
    elif promedio >= 3.0 and promedio <4.0:
        return("En recuperación")
    else promedio:
        return("Reprobado")
    
menu = ""
estudiantes = 0
while estudiantes:
    
    print(f"Total de estudiantes registrados: {estudiantes}")
    
    el menu deberia decir que si quiere registrar mas estudiantes 
    y de paso preguntar cuantos estudiantes quieren registrar
