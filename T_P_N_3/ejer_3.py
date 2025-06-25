#Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla todos los 
# números impares desde 1 hasta ese número separados por comas.


n = int(input("Introduce un número entero positivo: "))


impares = []

for i in range(1, n + 1):
    if i % 2 != 0:
        impares.append(str(i))  # Convertimos a string para poder unirlos con comas


print(", ".join(impares))
