#num is even or odd
num=int(input("enter a num:"))
if num%2==0:
 print("the num is even")
else:
 print("the num is odd")

#num is positive or negative
num=int(input("enter a num:"))
if num>0:
 print("the num is positive")
else:
 print("the num is negative")

 #greatest among three
num1=int(input("enter 1st num:"))
num2=int(input("enter 2nd num:"))
num3=int(input("enter 3rd num:"))
if num1>=num2 and num1>=num3:
 print("the greatest num is:",num1)
elif num2>=num1 and num2>=num3:
 print("the greatest num is:",num2)
else:
 print ("the greatest num is:",num3)