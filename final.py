

def calc(student_name=""):
    total_weighted_score = 0
    total_weight_used = 0
    # These will initialize the total weighted score and total weight used to 0, which will be updated as the user inputs their scores and weights.
    while True:
        try:
            category_name = input(f"{student_name}, please enter category name (or type 'done' to finish): ")
            if category_name.lower() == 'done':
                break
# This will prompt the user to enter the category name for each grade category (e.g., Homework, Exams, etc.). If the user types 'done', the loop will break and the program will proceed to calculate the final grade.
            score_input = input(f"Enter your score percentage for {category_name} (e.g., 85): ")
            score = float(score_input)
# This will prompt the user to enter their score percentage for the category. The input is converted to a float to allow for decimal values.
            weight_input = input(f"Enter the weight percentage for {category_name} (e.g., 20 (DON'T PUT A % SIGN)): ")
            weight = float(weight_input)
# This will prompt the user to enter the weight percentage for the category. The input is converted to a float to allow for decimal values.
            weighted_score = (score * weight) / 100
            total_weighted_score += weighted_score
            total_weight_used += weight
# This will calculate the weighted score for the category by multiplying the score by the weight and dividing by 100. The weighted score is then added to the total weighted score, and the weight is added to the total weight used.
        except ValueError:
            print("Invalid input. Please enter numerical values for score and weight.")
            continue
# This will catch any ValueError exceptions that occur if the user enters non-numeric values for score or weight. It will print an error message and prompt the user to enter the values again. A ValueError can occur if the user enters something that cannot be converted to a float, such as letters or special characters.
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            break 
# This will catch any other unexpected exceptions that may occur during the input process. It will print the error message and break the loop to prevent the program from crashing. This is just to ensure that any unaccounted-for errors are handled gracefully.
    if total_weight_used > 0:

        final_grade = total_weighted_score * (100 / total_weight_used) if total_weight_used != 0 else 0
        print(f"Total weighted grade: {final_grade:.2f}%")
# This will check if the total weight used is greater than 0 to avoid division by zero. If it is, it will calculate the final grade by dividing the total weighted score by the total weight used and multiplying by 100 to get a percentage. The final grade is then printed with two decimal places.
    else:
        print("No grades entered. Exiting calculator.")

    grades = ["A", "B", "C", "D", "F"]
    number = final_grade
    if number >= 90:
        print("Your letter grade is: " + grades[0])
    elif number >= 80:      
        print("Your letter grade is: " + grades[1])
    elif number >= 70:
        print("Your letter grade is: " + grades[2])
    elif number >= 60:
        print("Your letter grade is: " + grades[3])
    else:    
        print("Your letter grade is: " + grades[4])
# This will determine the letter grade based on the final grade percentage. It uses a series of if-elif-else statements to check the range of the final grade and print the corresponding letter grade from the grades list. This is to make it clear and easy to understand for the user what their letter grade is based on their final percentage grade.

def thanks(name_1, grade_year):
    print(f"Thank you {name_1} for using the calculator, I hope you have a good rest of your {grade_year}th year! ")




print("Welcome to the grade calculator! ")
name = input("What is your name? ")
year= int(input("What grade number are you in? (ex. Freshmen = 9) "))
calc(student_name=name)
thanks(name,year)






