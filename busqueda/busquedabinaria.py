def busqueda_binaria(lista, objetivo, inicio, fin):
    centro = (inicio + fin) // 2
    
    if lista[centro] == objetivo:
        return centro
    elif lista[centro] < objetivo:
        return busqueda_binaria(lista, objetivo, centro + 1, fin)
    else: 
        return busqueda_binaria(lista, objetivo, inicio, centro - 1)
    


lista = [1, 3, 5, 6, 7, 9, 11, 13, 15, 20, 27, 34, 39, 50]
numero_objetivo = 27
inicio_busqueda = 0
fin_busqueda = len(lista) - 1

resultado = busqueda_binaria(lista,numero_objetivo,inicio_busqueda, fin_busqueda )

if resultado is None:
    print(f"el numero {numero_objetivo} NO se encuentra en la lista.")
else:
    print(f"el numero {numero_objetivo} se encuentra en la posicion {resultado}")