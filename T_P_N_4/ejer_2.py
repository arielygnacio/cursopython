#Escribir un programa que pregunte al usuario la fecha de su nacimiento en formato dd/mm/aaaa y 
#muestra por pantalla, el día, el mes y el año. Adaptar el programa anterior para que también funcione 
#cuando el día o el mes se introduzcan con un solo carácter.


fecha_nac = input("Ingrese su fecha de nacimiento con el formato dd/mm/aaaa : ")


dia, mes, anio = fecha_nac.split("/")

print("Su día de nacimiento es:", dia)
print("Su mes de nacimiento es:", mes)
print("Su año de nacimiento es:", anio)
