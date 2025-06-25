#Los alumnos de un curso se han dividido en dos grupos A y B de acuerdo al sexo y el nombre. El grupo A 
#está formado por las mujeres con un nombre anterior a la M y los hombres con un nombre posterior a la 
#N y el grupo B por el resto. Escribir un programa que pregunte al usuario su nombre y sexo, y muestre 
#por pantalla el grupo que le corresponde.


nombre = input("Introduce tu nombre: ").strip().capitalize()

sexo = input("Introduce tu sexo (M para masculino, F para femenino): ").strip().upper()


if (sexo == "F" and nombre < "M") or (sexo == "M" and nombre > "N"):
    grupo = "Grupo A"
else:
    grupo = "Grupo B"


print(f"Te corresponde el {grupo}.")