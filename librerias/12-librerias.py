import math
import random
import os

print(math.floor(3.5))
print(math.ceil(3.5))
print(int(math.sqrt(9)))

print(random.random()*10)
print(random.randint(7,20))
alumnos = ['ariadna', 'braian', 'eric', 'julieta', 'leonela', 'miriam', 'augusto', 'javier', 'ariel', 'giannina']
print(random.choice(alumnos))


print('!HOLA¡')
if os.name == 'nt':
    os.system('cls')
else:
    os.system('clear')


print('!CHAU¡')

print(os.getcwd())