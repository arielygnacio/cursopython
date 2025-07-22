def shell_sort(lista):
    n = len(lista)
    salto = n // 2
    
    while salto > 0:
        for i in range(salto, n):
            temp = lista[i]
            j = i
            
            while j >= salto and lista[j - salto] > temp:
                lista[j] = lista[j - salto]
                j -= salto
            lista[j] = temp
            
        salto //= 2
        
    return lista

lista = [64, 25, 12, 22, 11, 90]        
lista_ordenada = shell_sort(lista)
print(f"lista ordenada: {lista_ordenada}")
        