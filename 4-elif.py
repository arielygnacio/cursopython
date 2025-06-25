nota = float(input('ingrese una nota entre 1 y 10: '))

if nota >= 9 and nota <= 10:
    print('Sobresaliente')
elif 8 <= nota < 9 :
    print('muy bueno')
elif 7 <= nota < 8:
    print('bueno')
elif 6 <= nota < 7:
    print('Regular')
else:
    print('Insuficiente')