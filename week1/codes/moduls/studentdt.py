def get_deatils():
    name=input("enter student name:")
    roll=int(input("enter student roll no:"))
    age=int(input("enter student age:"))

    return name,roll,age

def display(name,roll,age):
    print("------students deatils-----")
    print("name:",name)
    print("roll:",roll)
    print("age:",age)