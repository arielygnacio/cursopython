#Escribir un programa que almacene las asignaturas de una asignatura (por ejemplo Matemáticas, Física, 
#Química, Historia y Lengua) en una lista y la muestre por pantalla el mensaje Yo estudio 
#<asignatura>, donde <asignatura> es cada una de las asignaturas de la lista. 

asignaturas = ["matematicas", "fisica", "quimica", "lengua", "ingles", "historia"]

for asignatura in asignaturas:
    print(f"Yo estudio {asignatura}")