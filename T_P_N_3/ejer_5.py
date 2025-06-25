#Escribir un programa que pregunte al usuario una cantidad a invertir, el interés anual y el número de 
#años, y muestre por pantalla el capital obtenido en la inversión cada año que dura la inversión.


capital_inicial = float(input("Cantidad a invertir: "))
interes_anual = float(input("Interés anual (en %): "))
anios = int(input("Número de años: "))


interes_decimal = interes_anual / 100


for año in range(1, anios + 1):
    capital = capital_inicial * (1 + interes_decimal) ** año
    print(f"Año {año}: ${capital:.2f}")
