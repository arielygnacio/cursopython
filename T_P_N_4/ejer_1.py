# Escribir un programa que pida al usuario que ingrese su número de teléfono celular en formato
# internacional (ej: +54 9 381 3849277) y mostrarlo por pantalla en formato local (ej: 153849277).



numero = input("Ingresá tu número en formato internacional (ej: +5493813849277): ")


numero_real = numero[-7:]


numero_local = "15" + numero_real


print("Tu número en formato local es:", numero_local)


