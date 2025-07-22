def merge_sort(lista):
    if len(lista) > 1:
        centro = len(lista) // 2
        mitad_izquierda = lista[:centro]
        mitad_derecha = lista[centro:]
        
        merge_sort(mitad_izquierda)
        merge_sort(mitad_derecha)
        
        i = j = k = 0
        
        while i < len(mitad_izquierda) and j < len(mitad_derecha):
            if mitad_izquierda[i] < mitad_derecha[j]:
                lista[k] = mitad_izquierda[i]
                i += 1
            else:
                lista[k] = mitad_derecha[j]
                j += 1
            k +=  1
            
        while j < len(mitad_derecha):
            lista[k] = mitad_derecha[i]
            i += 1
            k += 1
            
        while j < len(mitad_izquierda):
            lista[k] = mitad_izquierda[i]
            i += 1
            k += 1
            
    return lista

lista = [64, 25, 12, 22, 11, 90]        
lista_ordenada = merge_sort(lista)
print(f"lista ordenada: {lista_ordenada}")        