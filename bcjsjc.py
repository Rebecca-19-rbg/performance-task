







name = input("What is your name? ")

print("Hello ", name, "! Let's calculate your overall grade based on your assignments.")


assign = input("What is the assignment called? ")
score = int(input("What grade did you get on it? "))
weight = int(input("How much does the assignment weigh? (Don't put %) "))








assignments = [
    {"assignment": assign, "score": score, "weight": weight},
]







another = input("Do you have another assignment to enter? (yes/no) ")

if another == "yes": 
    # i have to put a thing here to add the assignment to the list of assignments and then loop back to asking if they have another assignment
    assign = input("What is the assignment called? ")
    score = int(input("What grade did you get on it? "))
    weight = int(input("How much does the assignment weigh? (Don't put %) "))
    assignments.append({"assignment": assign, "score": score, "weight": weight})
    
else:
    print("Here are your assignments: ")
    for assignment in assignments:
        print("- ", assignment)
        correct = input("Are these correct? (yes/no) ")
        if correct == "no":
            print("Please re-enter your assignments.")

    else:
        print("Your overall grade is:" + str(calc(assignments)))  # Assuming calc is a function that calculates the overall grade based on assignments list
















