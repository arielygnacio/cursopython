import sys

class Student: 
    def __init__(self, name, course):
        if not name:
            print('Falta nombre')
            sys.exit()
        if not course:
            print('Falta el curso')
            sys.exit()
        
        self.name = name
        self.course = course

def main():
    student = get_student()
    print(f'{student.name} courses {student.course}')
    
def get_student():
    name = input('First Name: ')
    course = input('Course: ')
    
    student = Student(name, course)
    return student

if __name__ == '__main__':
    main()