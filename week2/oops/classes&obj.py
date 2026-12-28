# #1
# class student:
#     def __init__(self):
#         self.name=input("enter name:")
#         self.roll=int(input("enter roll.no:"))
#         self.age=int(input("enter age:"))
#     def display(self):
#         print("name:",self.name)
#         print("roll:",self.roll)
#         print("age:",self.age)
# s1=student()
# s2=student()
# print("student 1 details:")
# s1.display()
# print("student 1 details:")
# s1.display()
# print("student 2 details:")
# s2.display()

#2
class employee:
    def __init__(self):
     self.name=input("enter name:")
     self.salary=int(input("enter salary:"))
     self.bonous=self.salary*10/100
    def calculate(self):
        print(self.bonous)

e=employee()
e.calculate()


