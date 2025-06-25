tup = ('uno', 2, 3.14)
print(tup)

tup2 = (3,) # Tupla de un sólo elemento
print(type(tup2))

# tup[0] = 'cuatro' # No se puede modificar

print(tup.index('uno'))

def registracion() -> tuple:
    nombre = input('Ingrese su nombre: ')
    apellido = input('Ingrese su apellido: ')
    edad = int(input('Ingrese su edad: '))

    return nombre, apellido, edad

# usuario = registracion()[0]
# nombre = usuario[0]
# apellido = usuario[1]
# edad = usuario[2]
nombre, apellido, edad = registracion()
print(nombre, apellido, edad)

print('dos' in tup)