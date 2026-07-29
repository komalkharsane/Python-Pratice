# ASSIGNMENT  Day_2
#1_Store your name,age,city,collage and course in variables and print them.
#2_Take Name, Mobile Number, and Email as input from the user and display them
#3_Use type()to check the data type of every variable
#4_Take Age using int()percentage using float().
#5_Print all the details in neat format

name =input("Enter your name:")
age = int(input("Enter your age:"))
#percentage = ("Enter your Percentage:")
city = input("Enter your city:")

collage = input("Enter Your collage:")
course = input("Enter your course:")
mobile_number = input("Enter your mobile number:")
email = input("Enter your email:")
percentage = float(input("Enter your Percentage:"))

print("/n------Student Personal Details-------")
print("Name:",name)
print("Age:",age)
#print("Percentage:",percentage)
print("City:",city)

print("Collage:",collage)
print("Course:",course)
print("Mobile Number:",mobile_number)
print("Email:",email)
print("Percentage:",percentage)

print(type(name))
print(type(age))
print(type(city))
print(type(collage))
print(type(course))
print(type(mobile_number))
print(type(email))
print(type(percentage))