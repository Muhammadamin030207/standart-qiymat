class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Salom, mening ismim {self.name}!"
    
person1 = Person("Azizbek")
person2 = Person("Asadbek")

print(person1.greet())
print(person2.greet())


class Calculator:
    def add(self, son1=0, son2=0):  
        return son1 + son2
        
    def hello(self, name="Asadbek"):
        return f"Salom, {name}!"  


calculator1 = Calculator()
print(calculator1.add(5, 7))
print(calculator1.add())   

print(calculator1.hello())
print(calculator1.hello("Nodir"))


class Student:
    def __init__(self, level):
        self.level = level

    def a(self):
        self.level += 1
        return f"Yangi level: {self.level}"
    
student1 = Student(3)
student2 = Student(1)

print(student1.a())
print(student2.a())
print(student2.a())
