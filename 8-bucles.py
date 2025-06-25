contador = 0
while contador < 10:
    print(contador, end=' ')
    contador += 1

print()

# pedir números al usuario y mostrar sólo los número positivos
while True:
    n = int(input('Ingrese un número (0 para salir):'))

    if n < 0:
        continue # Omite el resto de las instrucciones del bucle y salta a la primera

    print(f'El número es {n}')

    if n == 0:
        break # Interrumpe la ejecución del bucle y sale de él