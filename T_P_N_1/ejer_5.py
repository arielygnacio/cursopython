#Escribir un programa que lea un entero positivo, n, introducido por el usuario y después muestre en
#pantalla la suma de todos los enteros desde 1 hasta n. La suma de los primeros enteros positivos puede
#ser calculada de la siguiente forma: suma = (n * (n + 1))


n = int(input('Ingrese un número entero positivo: '))
if n <= 0:
 print("Error: El número debe ser positivo.")
else:
 suma = (n * (n + 1)) // 2  
print(f"La suma de los primeros {n} números enteros es: {suma}")
