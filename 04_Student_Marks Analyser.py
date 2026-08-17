#Student Marks Analyser
student = []
for i in range(1, 6):
    marks = int(input(f"Enter Mark {i}:"))
    student.append(marks)
total_marks = sum(student)
print("Total Marks:", total_marks)
average = total_marks / 5
print("Average Marks:", average)
highest = max(student)
print("Highest Matks:", highest)
lowest = min(student)
print("Lowest Marks:",lowest)