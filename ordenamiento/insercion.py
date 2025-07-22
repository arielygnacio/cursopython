def insertion_sort(lista):

    n = len(lista)
    for i in range(1, n):
        item = lista[i]
        j = i - 1
        while j >= 0 and item  < lista[j]:
            lista[j + 1] = lista[j]
            j -= 1
            
        lista[j + 1] = item
        
    return lista
        
lista = [64, 25, 12, 22, 11, 90]        
lista_ordenada = insertion_sort(lista)
print(f"lista ordenada: {lista_ordenada}")