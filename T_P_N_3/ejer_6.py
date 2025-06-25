#Escribir un programa que pida al usuario que ingrese un numero y muestre su tabla de multiplicar


numero = int(input("Introduce un número para ver su tabla de multiplicar: "))


print(f"\nTabla de multiplicar del {numero}:")

for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
