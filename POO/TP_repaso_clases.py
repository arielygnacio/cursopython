#Diseñar un sistema de gestion universitaria que registre los estudiantes.
#Profesor, carreras, materias y examenes.
from datetime import date
import tkinter as tk


class person:
    def __init__(self, name: str, dob: date, file: int, city: str, street:str, number: int) -> None:
        self.name = name
        self.dob = dob
        self.file = file
        self.address = address(city, street, number)
        
class address:
    def __init__(self, city: str, street:str, number: int) -> None:
        self.city = city
        self.street = street
        self.number = number    

class student(person):
    def __init__(self, name: str, dob: date, file: int, city: str, street:str, number: int, career: 'career') -> None:
        super().__init__(name, dob, file, city, street, number )
        self.career = career
        
    
    
class teacher(person):
    def __init__(self, name: str, dob: date, file: int, city: str, street:str, number: int) -> None:
        super().__init__(name, dob, file,city, street, number)
        self.subject: list['subject'] = []
        
class career:
    def __init__(self, code: str, name: str, subjects: list['subject']) -> None:
        self.code = code
        self.name = name
        self.subjects = subjects
        
class subject:
    def __init__(self, code: str, nome: str) -> None:
        self.code = code
        self.name = nome
        self.exams: list['exam'] = []
        self.career: list['career'] = []
        
class exam:
    def __init__(self, id:int, date: date, subject: 'subject', teacher: 'teacher') -> None:
        self.date = date
        self.subject = subject
        self.teacher = teacher
        

  
    class Course:
        def __init__(self, name, duration):
            self.name = name
            self.duration = duration

        def __str__(self):
            return f"Course(Name: {self.name}, Duration: {self.duration} years)"
    
class subject:
    def __init__(self, title, credits):
        self.title = title
        self.credits = credits

    def __str__(self):
        return f"Subject(Title: {self.title}, Credits: {self.credits})"
    
class exam:
    def __init__(self, subject, date):
        self.subject = subject
        self.date = date

    def __str__(self):
        return f"Exam(Subject: {self.subject.title}, Date: {self.date})"
    