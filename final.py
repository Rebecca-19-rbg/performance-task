

def calc(student_name=""):
    total_weighted_score = 0
    total_weight_used = 0
    while True:
        try:
            category_name = input(f"{student_name}, please enter category name (or type 'done' to finish): ")
            if category_name.lower() == 'done':
                break

            score_input = input(f"Enter your score percentage for {category_name} (e.g., 85): ")
            score = float(score_input)

            weight_input = input(f"Enter the weight percentage for {category_name} (e.g., 20 (DON'T PUT A % SIGN)): ")
            weight = float(weight_input)

            weighted_score = (score * weight) / 100
            total_weighted_score += weighted_score
            total_weight_used += weight
        except ValueError:
            print("Invalid input. Please enter numerical values for score and weight.")
            continue
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            break 

    if total_weight_used > 0:

        final_grade = total_weighted_score * (100 / total_weight_used) if total_weight_used != 0 else 0
        print(f"Total weighted grade: {final_grade:.2f}%")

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



def thanks(name_1, grade_year):
    print(f"Thank you {name_1} for using the calculator, I hope you have a good rest of your {grade_year}th year! ")




print("Welcome to the grade calculator! ")
name = input("What is your name? ")
year= int(input("What grade number are you in? (ex. Freshmen = 9) "))
calc(student_name=name)
thanks(name,year)







