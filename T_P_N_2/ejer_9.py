#La pizzería Bella Napoli ofrece pizzas vegetarianas y no vegetarianas a sus clientes. Los ingredientes 
#para cada tipo de pizza aparecen a continuación:
#● Ingredientes vegetarianos: Pimiento y tofu.
#● Ingredientes no vegetarianos: Peperoni, Jamón y Salmón.
#Escribir un programa que pregunte al usuario si quiere una pizza vegetariana o no, y en función de su 
#respuesta le muestre un menú con los ingredientes disponibles para que elija. Solo se puede elegir un 
#ingrediente además de la mozzarella y el tomate que están en todas las pizzas. Al fi nal se debe mostrar 
#por pantalla si la pizza elegida es vegetariana o no y todos los ingredientes que lleva.

# Preguntar si desea una pizza vegetariana

vegetariana = input('¿Desea una pizza vegetariana (s/n)? ').lower()

if vegetariana == 's':
    print('1 - Pimiento')
    print('2 - Tofu')
    
    eleccion = int(input('Elija un ingrediente (1 o 2): '))

    if eleccion == 1:
        ingrediente = 'Pimiento'
    elif eleccion == 2:
        ingrediente = 'Tofu'
    else:
        ingrediente = 'Desconocido'

    print('\nTu pizza es vegetariana.')
    print(f'Ingredientes: Mozzarella, Tomate y {ingrediente}')

elif vegetariana == 'n':
    print('1 - Peperoni')
    print('2 - Jamón')
    print('3 - Salmón')
    
    eleccion = int(input('Elija un ingrediente (1, 2 o 3): '))

    if eleccion == 1:
        ingrediente = 'Peperoni'
    elif eleccion == 2:
        ingrediente = 'Jamón'
    elif eleccion == 3:
        ingrediente = 'Salmón'
    else:
        ingrediente = 'Desconocido'

    print('\nTu pizza no es vegetariana.')
    print(f'Ingredientes: Mozzarella, Tomate y {ingrediente}')

else:
    print("Opción no válida. Por favor, responde con 's' o 'n'.")
