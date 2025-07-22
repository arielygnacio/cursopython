#dado 
def busqueda_lineal(lista, objetivo):
    for indice in range(len(lista)):
        if lista[indice] == objetivo:
            return indice
    return None    
lista = [1, 3, 5, 6, 7, 9, 11, 13, 15, 20, 27, 34, 39, 50]
numero_objetivo = 39

resultado = busqueda_lineal(lista, numero_objetivo)

if resultado is None:
    print(f"el numero {numero_objetivo} NO se encuentra en la lista.")
else:
    print(f"el numero {numero_objetivo} se encuentra en la posicion {resultado}")