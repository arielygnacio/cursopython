def cuadrado(n):
    return n * n

def main():
    num = int (input('ingrese un numero: '))
    resultado = cuadrado(num)
    print(f'el cuadrado de {num} es {resultado}')
    print(f'el cuadrado de {num} es {cuadrado(num)}')

main()