def selection_sort(lista):
    n = len(lista)
    for i in range(n - 1):
        indice_del_menor = i
        
        for j in range(i + 1, n):
            if lista[j] < lista[indice_del_menor]:
                indice_del_menor = j
                
        if indice_del_menor != i:
            lista[i], lista[indice_del_menor] = lista[indice_del_menor], lista[i]
            
    return lista

lista = [64, 25, 12, 22, 11, 90]        
lista_ordenada = selection_sort(lista)
print(f"lista ordenada: {lista_ordenada}")
        