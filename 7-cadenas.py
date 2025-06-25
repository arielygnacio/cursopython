cadena = 'Programación'

print(len(cadena))

print(cadena[0])
print(cadena[5])
print(cadena[-1])

for i in range(len(cadena)):
    print(cadena[i], end=' ')
print()

for c in cadena:
    print(c, end=' ')
print()

print(cadena[1:5]) # Imprime los caracteres del índice 1 al 4
print(cadena[:5]) # Imprime los primeros 5 caracteres 
print(cadena[5:]) # Imprime desde el índice 5 hasta el final
print(cadena[-5:]) # Imprime los últimos 5 caracteres
print(cadena[::2]) # Imprime los caracteres en posiciones pares
print(cadena[::-1]) # Imprime la cadena al revés
print(cadena[-5:0:-1]) # No incluye al segundo índice

cantidad_de_a = 0
for c in cadena:
    if c == 'a':
        cantidad_de_a += 1

print(cantidad_de_a)

print(f'{'á'<'a'}')