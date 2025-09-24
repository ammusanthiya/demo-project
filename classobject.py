# 1. Student details in without init.
class Student:
    def details(self):
        print("My name is",self.name,"favorite subject is", self.subject)
student1=Student()
student2=Student()

student1.name="rama"
student1.subject="tamil"

student2.name="ammu"
student2.subject="science"

student1.details()
student2.details()
print()

# 2. fruits in with init.
class Fruits:
    def __init__(self, name, color,):
        self.name = name
        self.color = color
    def details(self):
        print("I like", self.name, "it is a", self.color, "color." )
fruit1 = Fruits("apple", "red")
fruit2 = Fruits("banana", "yellow")
fruit1.details()
fruit2.details()

        

         
print()

print("just for try")

class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def details(self):
        print("my name is", self.name," i am ", self.age,"years old.")
person1 = person("diya", 23)
person2 = person("chita", 24)
person1.details()
person2.details()
        