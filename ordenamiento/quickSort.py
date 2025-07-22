def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    else:
        #pivot = lista[len(lista) // 2]
        pivot = lista[-1]
        menores =  [x for x in lista if x < pivot]
        iguales =  [x for x in lista if x == pivot]
        mayores = [x for x in lista if x > pivot]
        
        return quick_sort(menores) + iguales + quick_sort(mayores)
    
lista = [64, 25, 12, 22, 11, 90]        
lista_ordenada = quick_sort(lista)
print(f"lista ordenada: {lista_ordenada}")            