import math

def ejer1():
    print("=== EJERCICIO 1 ===")
    precio = float(input("Ingrese el precio del producto: "))
    codigo = int(input("Ingrese el codigo de descuento (1=Estudiante, 2=Empleado, 3=Cliente frecuente): "))

    descuento = 0
    if codigo == 1:
        descuento = 0.10
    elif codigo == 2:
        descuento = 0.15
    elif codigo == 3:
        descuento = 0.20
    else:
        print("Codigo no valido.")

    precio_final = precio - (precio * descuento)
    if precio > 500:
        precio_final -= precio * 0.05

    print(f"El precio final es: {precio_final:.2f}\n")


def ejer2():
    print("=== EJERCICIO 2 ===")
    nota = int(input("Ingrese una nota (0-20): "))

    if nota < 0 or nota > 20:
        print("Error: la nota debe estar entre 0 y 20.")
    else:
        if 0 <= nota <= 10:
            print("Desaprobado")
        elif 11 <= nota <= 13:
            print("Regular")
        elif 14 <= nota <= 17:
            print("Bueno")
        elif 18 <= nota <= 20:
            print("Excelente")

        if nota >= 14 and nota % 2 == 0:
            print("Buen desempeno con nota par")

        if nota % 2 == 1 or nota < 11:
            print("Necesita reforzar")

        print(f"Raiz cuadrada: {math.sqrt(nota):.1f}")
        print(f"Potencia al cubo: {nota ** 3}\n")


def main():
    ejer1()  # primero corre ejercicio 1
    ejer2()  # luego corre ejercicio 2

if __name__ == "__main__":
    main()

