compras = [] # Lista vacía

compras = ['pan', 'leche', 'huevo'] # Lista con elementos

print(compras)
print(type(compras)) 

item = compras[0] # Obtiene el primer elemnto de la lista
print(item)

compras.append('azucar') # Añade un elemento al final de la lista
print(compras)

compras.insert(-1, 'sal') # Inserta un elemento en la posición especificada
print(compras)

compras.sort() # Ordena la lista de forma ascendiente
print(compras)

compras.reverse() # Invierte el orden de los elementos de la lista
print(compras)

item = compras.pop() # Quita el último elemento de la lista
print(compras, item)

compras.pop(1) # Quita de la lista el elemento en la posición 1
print(compras)

compras.remove('sal') # Elimina al elemento de valor 'sal' de la lista
print(compras)

compras.clear() # Elimita todos los elementos de la lista
print(compras)

a = ['capacitor', 'diodo', 'resitencia']
b = a.copy() # Devuelve una copia de lista
b.append('transistor')
print(b)
print(a)

c = [1, 'gato', True, ['otra', 'lista']] # Los elemenos de la lista puede ser de diferentes tipos
print(c)

sublista = c[3]
print(sublista)

item_sublista = c[3][1]
print(item_sublista)
print(type(c[3]))
item = c[3].pop()
print(c[3])

d = a + c
print(d)

vector = [''] * 10
print(vector)

vector[3] = 'hadooken'
print(vector)

lista_cadena = 'Este es un texto de ejemplo'.split()
print(lista_cadena)

lista_rango = list(range(0,101,2))
print(lista_rango)

e = c.copy()
print(id(c))
print(id(e))