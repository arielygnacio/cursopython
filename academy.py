from datetime import date
from typing import List


# =======================
# Address
# =======================
class Address:
    def __init__(self, state: str, city: str, street: str, number: str, zip_code: str) -> None:
        self.state = state
        self.city = city
        self.street = street
        self.number = number
        self.zip_code = zip_code


# =======================
# Person
# =======================
class Person:
    def __init__(self, name: str, dob: date) -> None:
        self.__name = name
        self.__dob = dob

    @property
    def name(self): return self.__name

    @property
    def dob(self): return self.__dob

    @property
    def age(self) -> int:
        today = date.today()
        age = today.year - self.__dob.year
        if (today.month, today.day) < (self.__dob.month, self.__dob.day):
            age -= 1
        return age


# =======================
# Student
# =======================
class Student(Person):
    def __init__(self, name: str, dob: date, file_no: str, career: 'Career') -> None:
        super().__init__(name, dob)
        self.__file_no = file_no
        self.__career = career

    @property
    def file_no(self) -> str: return self.__file_no

    @property
    def career(self) -> 'Career': return self.__career


# =======================
# Teacher
# =======================
class Teacher(Person):
    def __init__(self, name: str, dob: date) -> None:
        super().__init__(name, dob)
        self.__subjects: List['Subject'] = []

    @property
    def subjects(self) -> List['Subject']: return self.__subjects

    def add_subject(self, subject: 'Subject') -> None:
        self.__subjects.append(subject)


# =======================
# Subject
# =======================
class Subject:
    def __init__(self, name: str, code: str) -> None:
        self.__name = name
        self.__code = code
        self.__careers: List['Career'] = []
        self.__teachers: List['Teacher'] = []

    # --- getters/setters estilo UML ---
    @property
    def name(self) -> str: return self.__name

    @name.setter
    def name(self, value: str): self.__name = value

    @property
    def code(self) -> str: return self.__code

    @code.setter
    def code(self, value: str): self.__code = value

    @property
    def careers(self) -> List['Career']: return self.__careers

    @property
    def teachers(self) -> List['Teacher']: return self.__teachers

    # --- métodos privados UML ---
    def add_career(self, career: 'Career') -> None:
        self.__careers.append(career)

    def add_teacher(self, teacher: 'Teacher') -> None:
        self.__teachers.append(teacher)

    def __str__(self) -> str:
        return f"{self.__code}: {self.__name}"


# =======================
# Career
# =======================
class Career:
    def __init__(self, name: str, code: str) -> None:
        self.__name = name
        self.__code = code
        self.__subjects: List['Subject'] = []

    # --- getters/setters estilo UML ---
    @property
    def name(self) -> str: return self.__name

    @name.setter
    def name(self, value: str): self.__name = value

    @property
    def code(self) -> str: return self.__code

    @code.setter
    def code(self, value: str): self.__code = value

    @property
    def subjects(self) -> List['Subject']: return self.__subjects

    # --- método privado UML ---
    def add_subject(self, subject: 'Subject') -> None:
        self.__subjects.append(subject)

    def __str__(self) -> str:
        return f"{self.__code}: {self.__name}"


# =======================
# Academy Management
# =======================
class AcademyManagement:
    def __init__(self) -> None:
        self.__careers: List[Career] = []
        self.__subjects: List[Subject] = []
        self.__teachers: List[Teacher] = []
        self.__students: List[Student] = []

    # --- métodos públicos UML ---
    def create_career(self, name: str, code: str) -> Career:
        career = Career(name, code)
        self.__add_career(career)
        return career

    def create_subject(self, name: str, code: str) -> Subject:
        subject = Subject(name, code)
        self.__add_subject(subject)
        return subject

    def assign_subject_to_career(self, subject: Subject, career: Career) -> None:
        career.add_subject(subject)
        subject.add_career(career)

    def enroll_student(self, name: str, dob: date, file_no: str, career: Career) -> Student:
        student = Student(name, dob, file_no, career)
        self.__add_student(student)
        return student

    def hire_teacher(self, name: str, dob: date) -> Teacher:
        teacher = Teacher(name, dob)
        self.__add_teacher(teacher)
        return teacher

    def assign_subject_to_teacher(self, subject: Subject, teacher: Teacher) -> None:
        teacher.add_subject(subject)
        subject.add_teacher(teacher)

    # --- getters de listas ---
    @property
    def careers(self) -> List[Career]: return self.__careers

    @property
    def subjects(self) -> List[Subject]: return self.__subjects

    @property
    def teachers(self) -> List[Teacher]: return self.__teachers

    @property
    def students(self) -> List[Student]: return self.__students

    # --- métodos privados UML ---
    def __add_career(self, career: Career) -> None:
        self.__careers.append(career)

    def __add_subject(self, subject: Subject) -> None:
        self.__subjects.append(subject)

    def __add_student(self, student: Student) -> None:
        self.__students.append(student)

    def __add_teacher(self, teacher: Teacher) -> None:
        self.__teachers.append(teacher)


# =======================
# Ejemplo de uso
# =======================
if __name__ == "__main__":
    academia = AcademyManagement()

    # Crear carrera y materia
    ingenieria = academia.create_career("Ingeniería", "ING")
    programacion = academia.create_subject("Programación", "PROG")

    # Relacionar materia con carrera
    academia.assign_subject_to_career(programacion, ingenieria)

    # Agregar profesor
    prof_ana = academia.hire_teacher("Ana Gómez", date(1980, 5, 10))
    academia.assign_subject_to_teacher(programacion, prof_ana)

    # Inscribir estudiante
    alumno_juan = academia.enroll_student("Juan Pérez", date(2000, 3, 15), "F123", ingenieria)

    # Ver resultados
    print(f"Carreras disponibles: {[c.name for c in academia.careers]}")
    print(f"Materias de Ingeniería: {[str(s) for s in ingenieria.subjects]}")
    print(f"Profesores de Programación: {[t.name for t in programacion.teachers]}")
    print(f"Alumno inscrito: {alumno_juan.name}, carrera: {alumno_juan.career.name}")
