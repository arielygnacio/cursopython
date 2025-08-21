class Student:
    '''
    Class Student

    Attributes: name, course, dob
    
    Methods: age
    '''
    def __init__(self, name: str, course: str, dob: str):
        self.name = name
        self.course = course
        self.dob = dob

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        if not name:
            raise TypeError('Falta nombre')
        self._name = name

    @property
    def course(self):
        return self._course
    
    @course.setter
    def course(self, course):
        if not course:
            raise TypeError('Falta curso')
        if course not in ['Python', 'Java', 'C++']:
            raise ValueError('Curso inválido')
        self._course = course

    @property
    def dob(self):
        return self._dob
    
    @dob.setter
    def dob(self, dob):
        try:
            self._dob = int(dob)
        except ValueError:
            raise ValueError('Fecha de nacimiento inválida')

    def __str__(self):
        return f'{self.name} courses {self.course}'
    
    def age(self):
        return 2025 - int(self.dob)
    
    @classmethod
    def get(cls):
        name = input('Nombre: ')
        course = input('Curso: ')
        dob = input('Fecha de nacimiento: ')
        return cls(name, course, dob)

def main():
    student = Student.get()
    print(student)

if __name__ == '__main__':
    main()