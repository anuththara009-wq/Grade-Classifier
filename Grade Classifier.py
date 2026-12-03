#Enter student scores
user_input = input("Enter student scores: ")

#list of scores and corresponding grades
scores = [float(score) for score in user_input.split(",")]

#create an empty list to store grades
grades = []

for score in scores:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    grades.append(grade)
    
    #Each student's score and grade
    print("\nStudent Results")
    print("----------------")
    
    for score, grade in zip(scores, grades):
        print(f"Score: {score:.1f} - Grade: {grade}")

    