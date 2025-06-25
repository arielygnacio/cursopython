#Escribir un programa que pregunte al usuario su edad y muestre por pantalla todos los años que ha 
# cumplido (desde 1 hasta su edad).


edad = int(input("¿Cuántos años tienes? "))


print("Has cumplido estos años:")
for año in range(1, edad + 1):
    print(año)
