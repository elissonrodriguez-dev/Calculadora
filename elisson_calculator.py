"""
    La forma mas renovada de hacer una calculadora con match-case mas legible
    para quienes no vienen de python ya que no hay Switch como otros lenguajes.
"""
import os

def limpiar():
    os.system("cls") # Limpia la consola luego de la operacion.

def pedir_valores():
        while True:
            try: 
                num1 = int(input("Ingrese el primer valor: "))
                num2 = int(input("Ingrese el segundo valor: "))
                return num1, num2
            except ValueError:
                print("Error: debes ingresar números enteros. Intenta de nuevo.")

def pausa():
    input("\n Presione Enter para continuar")
    limpiar()
    
while True:
    print("""
    ======= CALCULADORA ======
    1) Suma
    2) Resta
    3) Multiplicación
    4) División
    5) Salir  
    ==========================
        """)
    operation = input("Ingrese la operación que desea realizar: ")
    match operation:
        case "1":
            num1, num2 = pedir_valores()
            result = num1 + num2
            print("-" * 20) #Sangria para que se vea mejor el resultado
            print(f"La suma de {num1} + {num2} = {result}")
            print("-" * 20)
            pausa()
        case "2":
            num1, num2 = pedir_valores()
            result = num1 - num2
            print("-" * 21)
            print(f"La resta de {num1} - {num2} = {result}")
            print("-" * 21)
            pausa()
        case "3":
            num1, num2 = pedir_valores()
            result = num1 * num2
            print("-" * 31)
            print(f"La multiplicación de {num1} * {num2} = {result}")
            print("-" * 31)
            pausa()
        case "4":
            num1, num2 = pedir_valores()
            if num2 != 0:
                result = num1 / num2
                print("-" * 24)
                print(f"La división de {num1} / {num2} = {result}")
                print("-" * 24)
                pausa()
            else:
                print("-" * 25)
                print(f"La operación no puede ser ejecutada si el segundo valor es {num2}")
                print("-" * 25)
                pausa()
        case "5":
            print("-" * 40)
            print("Gracias por utilizar mi calculadora")
            print("-" * 40)
            break
        case _:
            print("-" * 20)
            print("Operación Invalida: La entrada no coincide debes elegir entre: \n 1, 2, 3, 4 o 5")
            print("-" * 20)
            pausa()