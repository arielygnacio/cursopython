#Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla la cuenta 
# atrás desde ese número hasta cero separados por comas.


n = int(input("Introduce un número entero positivo: "))


if n < 0:
    print("El número debe ser positivo.")
else:

    cuenta_atras = []

    for i in range(n, -1, -1):  
        cuenta_atras.append(str(i))  

    
    print(", ".join(cuenta_atras))
