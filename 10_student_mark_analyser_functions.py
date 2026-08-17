#Student Mark Analyser
#highest
def highest_mark(n):
    for key,value in n.items():
      high = max(n.values())
      if value == high:
         return key, value

#lowest
def lowest_mark(n):
    for key,value in n.items():
      low = min(n.values())
      if value == low:
         return key, value

#Average
def avg_marks(n):
   for key, value in n.items():
      avg = sum(n.values()) / len(n)
      return avg

students = {}
for i in range(1,6):
    name = input(f"Student {i} Name:")
    marks = int(input(f"Student {i} Mark:"))
    students[name] = marks

highest = highest_mark(students)
print("Highest Mark:", highest)
lowest = lowest_mark(students)
print("Lowest Mark:", lowest)
average = avg_marks(students)
print("Average Marks:", average)

