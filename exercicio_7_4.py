#This exercice makes a script tat asks for pizza ingredients an this loop whil go 
#until the user pass quit to the program

message = "\nTell the ingredient that you want on the pizza: "
message += "\nEnter quit to end the program. "

ingredient = ""
while ingredient != "quit":
    ingredient = input(message)
    if ingredient != "quit":
        print(f"You add {ingredient} to the pizza")
    else:
        print("Thank you for the preference")