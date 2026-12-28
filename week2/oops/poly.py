# #1
# class animal:
#     def sound(self):
#         print("animal makes sound")

# class dog(animal):
#     def sound(self):
#         print("dog barks")

# class cat(animal):
#     def sound(self):
#         print("cat mow")

# a=animal()
# d=dog()
# c=cat()

# a.sound()
# d.sound()
# c.sound()

# #2
# class vehicle:
#     def start(self):
#         print("vehicle is starting")

# class car(vehicle):
#     def start(self):
#         print("car starts with key")

# class bike(vehicle):
#     def start(self):
#         print("bike starts with button")

# v=vehicle()
# c=car()
# b=bike()

# v.start()
# c.start()
# b.start()

# #3
# class employee:
#     def __init__(self):
#         self.name=input("enter emp name:")
#         self.sal=int(input("basic salary:"))
#     def calculate_salary(self):
#         print(self.name)
#         print(self.sal)

# class manager(employee):
#     def __init__(self):
#         super().__init__()
#         self.mbonus=self.sal*20/100
#     def calculate_salary(self):
#             print("manager bonus",self.mbonus)

# class developer(employee):
#     def __init__(self):
#             super().__init__()
#             self.dbonus=self.sal*10/100
#     def calculate_salary(self):
#         print("developer bonus",self.dbonus)

# e=employee()
# m=manager()
# d=developer()

# e.calculate_salary()
# m.calculate_salary()
# d.calculate_salary()

# #4
class payment:
    def __init__(self):
        self.name=input("enter name:")
        self.payamount=int(input("enter payment amount:"))
    def make_payment(self):
        print(self.name)
        print(self.payamount)

class upipayment(payment):
     def __init__(self):
         super().__init__()
         self.upicashback=self.payamount*2/100
         self.finalamount=self.payamount-self.upicashback
     def make_payment(self):
         print(self.upicashback)
         print(self.finalamount)

class cardpayment(payment):
      def __init__(self):
             super().__init__()
             self.cardcashback=self.payamount*5/100
             self.finalamount=self.payamount-self.cardcashback
      def make_payment(self):
             print(self.cardcashback)
             print(self.finalamount)

p=payment()
u=upipayment()
c=cardpayment()

p.make_payment()
u.make_payment()
c.make_payment()


    




    



            


           
            



