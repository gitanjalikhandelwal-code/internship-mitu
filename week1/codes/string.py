#length of string
name=input("enter a string:")
length=len(name)
print("length of string is:",length)

#uppercase
us=input("enter a string:")
uppercase=us.upper()
print("string in uppercase:",uppercase)

#lowercase
lc=input("enter a string:")
lowercase=lc.lower()
print("string in lowercase:",lowercase)

#charector count
text=input("enter a string:")
charector=input("enter a char to count:")
count=text.count(charector)
print("charector appears",count)

#combine string
str1=input("enter 1st string:")
str2=input("enter 2nd string:")
result=str1+str2
print("combination:",result)