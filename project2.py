name=input("Enter your name: ")
while name=="":
	name=input("You have to Enter your name: ")
age=int(input("Enter your age: "))
if age<=0 or age>120 :
	age=int(input("This is an invalid age, Enter your age Again: "))
elif 0<age<18:
	print("According to our policy you can't sign up.")
is_student=input(f"Are you ({name}) a university student? (Yes/No):")
if is_student=="No":
	print("We are sorry you can't sign up.")
else:
	print(f"You {name} are a {age} years old university student and you're signed up.")