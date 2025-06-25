def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Valor inválido.')

try:
    n = leer_entero('Ingrese el numerador: ')
    m = leer_entero('Ingrese el denominador: ')

    print(f'El resultado de {n}/{m} es {n/m}')
except ZeroDivisionError:
    print(f'El resultado de {n}/{m} es infinito')
finally:
    print('Ocurrió un error. Contacte al administrador')