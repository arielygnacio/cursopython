#Para tributar un determinado impuesto se debe ser mayor de 18 años y tener unos ingresos iguales o 
#superiores a $100000 mensuales. Escribir un programa que pregunte al usuario su edad y sus ingresos 
# mensuales y muestre por pantalla si el usuario tiene que tributar o no.


edad = int(input("Introduce tu edad: "))

ingresos = float(input("Introduce tus ingresos mensuales: "))


if edad > 18 and ingresos >= 100000:

    print("Debes tributar.")

else:

    print("No debes tributar.")
