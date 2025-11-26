"""Calculadora básica escrita siguiendo la guía de estilo PEP 8."""

def sumar(a, b):
    """Devuelve la suma de dos números."""
    return a + b


def restar(a, b):
    """Devuelve la resta de dos números."""
    return a - b


def multiplicar(a, b):
    """Devuelve la multiplicación de dos números."""
    return a * b


def dividir(a, b):
    """Devuelve la división de dos números."""
    if b == 0:
        return "Error: no se puede dividir entre cero."
    return a / b


def mostrar_menu():
    """Muestra el menú de opciones al usuario."""
    print("\n--- Calculadora Básica ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")


def main():
    """Función principal que ejecuta la calculadora."""
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        if opcion == "5":
            print("Saliendo de la calculadora...")
            break

        if opcion not in {"1", "2", "3", "4"}:
            print("Opción inválida. Intenta de nuevo.")
            continue

        try:
            numero1 = float(input("Ingresa el primer número: "))
            numero2 = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("Entrada inválida. Debes escribir números.")
            continue

        if opcion == "1":
            resultado = sumar(numero1, numero2)
        elif opcion == "2":
            resultado = restar(numero1, numero2)
        elif opcion == "3":
            resultado = multiplicar(numero1, numero2)
        else:  # opción == "4"
            resultado = dividir(numero1, numero2)

        print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()

