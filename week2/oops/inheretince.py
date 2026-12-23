#single inheretance
#1
class animal:
    def eat(self):
        print("animal is eating")
class dog(animal):
    def bark(self):
        print("dog is barking")

d = dog()
d.eat()
d.bark()

#2
class student():
    def __init__(self):
          
           
          self.name=input("name:")
          self.roll_no=input("rollno.:")
          self.m1=int(input("marks1:"))
          self.m2=int(input("marks2:"))
          self.m3=int(input("marks3:"))

    

class result(student):
   
    def display_marks(self):
        print("name:",self.name)
        print("enroll:",self.roll_no)
        print("marks1=",self.m1)
        print("marks2=",self.m2)
        print("marks3=",self.m3)

r=result()
r.display_marks()        
