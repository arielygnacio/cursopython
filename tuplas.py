tup = ('uno', 2, 3.14)
print(tup)

tup2 = (3,) # tupla de un solo elemento
print(type(tup2))

# tup[0] = 'cuatro' no se puede modificar

print(tup.index('uno'))

def registracion():
    nombre = input('ingrese su nombre: ')
    apellido = input ('ingrese su apellido: ')
    edad = int(input('ingrese su edad: '))

    return [nombre, apellido, edad]
nombre, apellido, edad = registracion()
print(nombre, apellido, edad)

print('dos' in tup)
