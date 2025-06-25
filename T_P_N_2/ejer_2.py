#Escribir un programa que almacene la cadena de caracteres contraseña en una variable, pregunte al 
#usuario por la contraseña e imprima por pantalla si la contraseña introducida por el usuario coincide con 
#la guardada en la variable sin tener en cuenta mayúsculas y minúsculas.



contrasena_1 = "Python123"


contrasena_2 = input("Introduce la contraseña: ")


if contrasena_2.lower() == contrasena_1.lower():

    print("La contraseña es correcta.")

else:

    print("La contraseña es incorrecta.")
