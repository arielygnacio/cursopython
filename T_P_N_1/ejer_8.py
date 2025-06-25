#Escribir un programa que pregunte al usuario una cantidad a invertir, el interés anual y el número de
#años, y muestre por pantalla el capital obtenido en la inversión.


capital_inicial = float(input("Introduce la cantidad a invertir: "))

interes_anual = float(input("Introduce el interés anual (en %): "))

anios = int(input("Introduce el número de años: "))


capital_final = capital_inicial * ((1 + interes_anual / 100) ** anios)


print(f"Después de {anios} años, obtendrás {capital_final:.2f} Pesos, Dolares, Etc.")