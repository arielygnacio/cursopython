#Escribir un programa que pida al usuario dos números y muestre por pantalla su división. Si el divisor es 
#cero el programa debe mostrar un error.


N1 = float(input("Introduce el dividendo: "))
N2 = float(input("Introduce el divisor: "))


if N2 == 0:
    print("Error: No se puede dividir entre cero.")
else:
    resultado = N1 / N2
    print(f"El resultado de la división es: {resultado}")
