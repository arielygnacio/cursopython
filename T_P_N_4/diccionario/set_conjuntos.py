"""
temp_conjuntos= {"hola", "adios", "hola", 0, "aa", "aaaaaaaa"}
print(temp_conjuntos)
print(type(temp_conjuntos))
"""

try:
    c=5/0
    #d=2+"2"
except TypeError:
    print("Problema de tipos")
except ZeroDivisionError:
    print("No se puede dividir entre cero")