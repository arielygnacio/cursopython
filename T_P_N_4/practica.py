def Misterio(n):
    if n == 0:
        return 1
    else:
        return Misterio(n-1) * n

print(Misterio(5))  # Esto imprimirá 120

       