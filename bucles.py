contador = 0
while contador < 10:
    print(contador, end=' ')
    contador += 1


print ()




#pedir numeros al usuario y mostrar solo los positivos
while True:
    n = int(input('ingrese un numero (0 para salir): '))

    if n < 0:
        continue  
    
    print(f'el numero es {n}')

    if n == 0:
        break