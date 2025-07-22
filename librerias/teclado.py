import keyboard

print('''
    MENU
    s - Saludo
    e - Emoji
    d - Despedida
    x - Salir
''')

while True:
    c = keyboard.read_key()  # Lee una tecla

    match c:
        case 's':
            print('¡HOLA!')
        case 'e':
            print('<(-_-)>')
        case 'd':
            print('Que te vaya bien')
        case 'x':
            print('Saliendo...')
            break  # Sal del bucle
        case _:
            print('Opción no válida')
