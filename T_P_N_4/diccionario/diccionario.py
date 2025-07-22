diccionario = {} # se declara un diccionario vacio
print(type[diccionario])

d1 = {'Nombre' : 'Ariel', 'Apellido' : 'Dantur', 'Edad':40 }
print(d1)

d1 = dict(Nombre= 'Ariel', Apellido= 'Aguero', Edad=40)
print(d1)

d1 = dict([['Nombre','Ariel'],['Apellido','Aguero'],['edad',40]])
print(d1)


d2 = {'profesor' : d1, 'clase': 'Programacion'}
d2 = {
    'profesor': {
        'Nombre': 'Ariel',
        'Apellido': 'Aguero',
        'Edad': 40
    },
    'Clase': 'Programacion'
}
print(d2)

print(d1['Nombre']) 
print(d1)

(d1['nombre']) = 'ignacio'
print(d1)

(d1['localidad']) = 'alderetes'
print(d1)

for key in d1 :
    print(key)
    
for key in d1: 
    print(d1[key])

for key, value in d1.items():
    print(f'(key): (value)')

print(d1.get('edad'))
print(d1.get('DNI', '_'))

print(d1.keys())
print(d1.values())

print(d1.pop('localidad'))
print(d1)

print(d1.popitem())

d3 = {'Nombre' : 'Arieloo'}
d1.update(d3)
print(d1)
