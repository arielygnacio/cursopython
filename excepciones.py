def leer_entero(mensaje):
    while True: 
        try:
            return int(input(mensaje))
        except ValueError: 
            print('valor invalido')
        


try: 
    n = int(input('ingrese el numerador: '))
    m = int(input('ingrese el denomidor: '))

    print(F'el resultado de {n}/{m} es {n/m}')
except ZeroDivisionError: 
    print(f'el resultado de {n}/{m} es infinito')
finally:
    print('Ocurrio un error. Contacte al administrador')
 