# Función para sumar
def sumar(a, b):
    return a + b

# Función para restar
def restar(a, b):
    return a - b

# Función para multiplicar
def multiplicar(a, b):
    return a * b

# Función para dividir
def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir por cero."
    else:
        return a / b

# --- Parte principal de la calculadora ---

print("-----------------------------------")
print("        CALCULADORA BÁSICA         ")
print("-----------------------------------")

try:
    # Solicitar al usuario que ingrese el primer número
    num1 = float(input("Ingresa el primer número: "))
    # Solicitar al usuario que ingrese el segundo número
    num2 = float(input("Ingresa el segundo número: "))

    print("\nSelecciona la operación:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")

    # Solicitar al usuario que elija una opción
    opcion = input("Introduce tu opción (1/2/3/4): ")

    if opcion == '1':
        print(f"{num1} + {num2} = {sumar(num1, num2)}")
    elif opcion == '2':
        print(f"{num1} - {num2} = {restar(num1, num2)}")
    elif opcion == '3':
        print(f"{num1} * {num2} = {multiplicar(num1, num2)}")
    elif opcion == '4':
        resultado_division = dividir(num1, num2)
        print(f"{num1} / {num2} = {resultado_division}")
    else:
        print("Opción no válida. Por favor, elige una opción entre 1 y 4.")

except ValueError:
    print("Entrada inválida. Asegúrate de ingresar solo números.")
except Exception as e:
    print(f"Ocurrió un error inesperado: {e}")

print("\n-----------------------------------")
print("¡Gracias por usar la calculadora! ")
print("-----------------------------------")