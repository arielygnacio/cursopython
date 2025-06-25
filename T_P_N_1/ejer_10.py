#Imagina que acabas de abrir una nueva cuenta de ahorros que te ofrece el 4% de interés al año. Estos
#ahorros debido a intereses, que no se cobran hasta finales de año, se te añaden al balance final de tu
#cuenta de ahorros. Escribir un programa que comience leyendo la cantidad de dinero depositada en la
#cuenta de ahorros, introducida por el usuario. Después el programa debe calcular y mostrar por pantalla
#la cantidad de ahorros tras el primer, segundo y tercer años. Redondear cada cantidad a dos decimales.



deposito_inicial = float(input("Introduce la cantidad de dinero depositada: "))



interes_anual = 0.04



anio_1 = deposito_inicial * (1 + interes_anual)

anio_2 = anio_1 * (1 + interes_anual)

anio_3 = anio_2 * (1 + interes_anual)


print(f"Saldo tras el primer año: {anio_1:.2f}")

print(f"Saldo tras el segundo año: {anio_2:.2f}")

print(f"Saldo tras el tercer año: {anio_3:.2f}")
