compras = [] #lista vacia
compras = ['pan', 'leche', 'huevo']
#print(compras)
#print(type (compras))

#item = compras[0]
#print(item)

compras.append('azucar')
print(compras)

compras.insert(-2,'sal')
print(compras)

compras.sort()
print(compras)

compras.reverse
print(compras)

compras.pop
print(compras)

compras.remove('leche')
print(compras)

compras.clear()
print(compras)

a = ['capacitador', 'diodo', 'resistencia']
#b = a.copy

c = [1, 'gato', True, ['otra', 'lista']]
print(c)

sublista = c[3]
print(sublista)

item_sublista = c[3][1]
print(item_sublista)

print(type(c[3]))
c[3].pop()
print(c[3])

d = a + c
print(d)

vector = [0] * 10
print(vector)

vector[3] = 'hadooken'
print(vector)

lista_cadena = 'este es un texto de ejemplo'. split()
print(lista_cadena)

lista_rango = list(range(1, 101,2))
print(lista_rango)

e = c.copy


print(id(c))

print(id(e))