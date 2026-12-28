# #single inheretance
# 1
# class animal:
#     def eat(self):
#         print("animal is eating")
# class dog(animal):
#     def bark(self):
#         print("dog is barking")

# d = dog()
# d.eat()
# d.bark()

# #2
# class student():
#     def __init__(self):
          
           
#           self.name=input("name:")
#           self.roll_no=input("rollno.:")
#           self.m1=int(input("marks1:"))
#           self.m2=int(input("marks2:"))
#           self.m3=int(input("marks3:"))

    

# class result(student):
   
#     def display_marks(self):
#         print("name:",self.name)
#         print("enroll:",self.roll_no)
#         print("marks1=",self.m1)
#         print("marks2=",self.m2)
#         print("marks3=",self.m3)

# r=result()
# r.display_marks()        

# #3
# class employee():
#     def __init__(self):
#         self.name=input("enter name:")
#         self.salary=int(input("enter salary:"))
#     def details(self):
#         print("employee name:",self.name)
#         print("employee salary:",self.salary)
# class manager(employee):
#     def __init__(self):
      
#       super().__init__()
#       self.bonus=int(input("enter bonus:"))
#     def tsalary(self):
#         self.total=self.salary+self.bonus
#     def display(self):
#         print("name=",self.name)
#         print("salary=",self.salary)
#         print("bonus")
#         print("total=",self.total)

# m=manager()
# m.details()
# m.tsalary()
# m.display()

# #4
# class bankaccount():
#     def __init__(self):
#         self.name=input("account holder name:")
#         self.num=int(input("account number:"))

# class savingaccount(bankaccount):
#     def deposit(self):
#         self.bal=int(input("inital balace:"))
#         self.dep=int(input("deposite amount:"))
#         self.total=self.bal-self.dep

#     def display(self):
#         print("account holder name:",self.name)
#         print("account number:",self.num)
#         print("initial balabe:",self.bal)
#         print("deposit amount",self.dep)
#         print("final amount",self.total)
# s=savingaccount()
# s.deposit()
# s.display()

# #multilevel inheretance
# #1
# class student():
#     def __init__(self):
            
#             self.name=input("enter name:")
#             self.rollno=int(input("enter roll no.:"))

# class marks(student):
         
#          def get_marks(self):
#              self.m1=int(input("1st sub marks:"))
#              self.m2=int(input("2nd sub marks:"))  
#              self.m3=int(input("3rd sub marks:"))
#              self.total=self.m1+self.m2+self.m3

# class result(marks):
#          def display(self):
#              print("student name:",self.name)
#              print("roll no:",self.rollno)
#              print("marks:",self.m1,self.m2,self.m3)
#              print("total",self.total)

# r=result()
# r.get_marks()
# r.display()

# #2
# class person():
#     def __init__(self):
#           self.name=input("enter name:")
#           self.age=int(input("enter age:"))
#     def display_person(self):
#          print("name:",self.name) 
#          print("age:",self.age)

# class employee(person):
#       def __init__(self):
#            super().__init__()
#            self.id=input("enter employee id:")
#            self.dep=input("enter department:")
#       def display_employee(self):
#            print("id:",self.id)
#            print("department:",self.dep)

# class salary(employee):
#      def __init__(self):
#           super().__init__()
#           self.bsalary=int(input("enter basic salary:"))
#           self.bonus=self.bsalary*10/100
#           self.total=self.bsalary+self.bonus
#      def display_total(self):
#           print("basic salary:",self.bsalary)
#           print("bonus:",self.bonus)
#           print("total:",self.total)

# s=salary()
# s.display_person()
# s.display_employee()
# s.display_total()

# #3
# class customer():
#      def __init__(self):
#           self.name=input("enter customer name:")
#           self.id=input("enter customer id:")
#      def display_customer(self):
#           print(self.name)
#           print(self.id)

# class product(customer):
#       def __init__(self):
#            super().__init__()
#            self.pname=input("enter product name:")
#            self.price=int(input("enter product price:"))
#       def display_product(self):
#            print(self.pname)
#            print(self.price)

# class order(product):
#       def __init__(self):
#                 super().__init__()
#                 self.quantity=int(input("enter quantity"))
#                 self.total=self.price*self.quantity
#       def display_order(self):
#            print(self.quantity)
#            print(self.total)

# class payment(order):
#       def __init__(self):
#                 super().__init__()
#                 self.dis=self.total*10/100
#                 self.final=self.total-self.dis
#       def display_payment(self):
#             print(self.dis)
#             print(self.final)

# p=payment()
# p.display_customer()
# p.display_product()
# p.display_order()
# p.display_payment()

# #multiple
#1
class student():
     def __init__(self):
          self.name=input("enter name:")
          self.roll=int(input("enter roll no.:"))
          self.m1=int(input("enter marks1:"))
          self.m2=int(input("enter marks2:"))
          self.m3=int(input("enter marks3:"))
class sport():
     def __init__(self):
          self.sname=input("enter sport name:")
          self.smarks=int(input("enter sports marks:"))
class result(student,sport):
     def __init__(self):
          student.__init__(self)
          sport.__init__(self)
          self.atotal=self.m1+self.m2+self.m3
          self.gtotal=self.atotal+self.smarks
     def display(self):
          print(self.atotal)
          print(self.gtotal)
r=result()
r.display()
     
     

           
     
                    
          
     
     





             
             




