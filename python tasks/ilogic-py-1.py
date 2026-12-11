student_name = input("Enter the student's name: ")
total_marks = 0
subjects = {}
for i in range(3):
    marks = float(input(f"Enter marks for subject {i + 1}: "))
    result = "Pass" if marks >= 35 else "Fail"
    subjects[f"Subject {i + 1}"] = {marks, result}

    total_marks = total_marks + marks
average_marks = total_marks / 3
print(f"Student: {student_name}")
print(f"Average Marks: {average_marks:.2f}")
print(f"Total Marks: {total_marks}")
print("Subject-wise Results:")
for subject, details in subjects.items():
    marks, result = details
    print(f"{subject}: Marks = {marks}, Result = {result}")