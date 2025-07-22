cadena = 'Programacion'
print(' ')
print(len(cadena))
print(' ')

print(cadena[0])
print(cadena[5])
print(cadena[-1])

for i in range (len(cadena)):
    print(cadena[i], end=' ')
print()

for c in cadena:
    print (c, end=' ')
print()

print(cadena[1:5]) # imprime los caracteres de 1 al 4
print(cadena[:5]) # imprime los primeros 5 caracteres
print(cadena[5:]) # imprime desde el indice 5 hasta el final
print(cadena[-5:]) # imprime los ultimos 5 caracteres
print(cadena[::2]) # imprime los caracteres en posiociones pares
print(cadena[::-1]) # imprime la cadena al reves
print(cadena[-5:0:-1])

cantidad_de_a = 0
for c in cadena:
    if c == 'a':
        cantidad_de_a += 1
print(cantidad_de_a)