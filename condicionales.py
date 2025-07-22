#comparador de dos numeros

num1 =  int(input ('ingrese un numero: '))
num2 =  int(input ('ingrese otro numero: '))

if num1 > num2: 
    print(f'el numero {num1} es mayor que {num2}.')
else: 
    if num1 < num2:
        print(f'el numero {num1} es menor que {num2}.')
    else:
        print(f'los numeros {num1} y {num2} son iguales.')

#----------------------------------------------------------

if num1 > num2: 
    print(f'el numero {num1} es mayor que {num2}.')
elif num1 < num2:
    print(f'el numero {num1} es menor que {num2}.')
else:
    print(f'los numeros {num1} y {num2} son iguales.')    