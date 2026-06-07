#challenge
name=input("Enter name: ")
Marks_in_subject_1 = int(input("Marks in subject 1: "))
Marks_in_subject_2 = int(input("Marks in subject 2: "))
Marks_in_subject_3 = int(input("Marks in subject 3: "))
total_marks = Marks_in_subject_1 + Marks_in_subject_2 + Marks_in_subject_3
average_marks = total_marks / 3     
print("Name:", name)
print("Total:", total_marks)
print("Average:", average_marks)