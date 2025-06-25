#Escribir un programa que pregunte al usuario por el número de horas trabajadas y el coste por hora.
#Después debe mostrar por pantalla la paga que le corresponde.

horas = float(input('Ingrese las horas trabajadas: '))
costo = float(input('Ingrese el costo por hora: '))
    
pago = horas * costo
    
print(f"El pago por las horas trabajadas es de: ${pago:.2f}")

