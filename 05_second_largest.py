#Find the Second Largest
numbers = []
for i in range(1, 6):
    num = int(input(f"Enter Number {i}:"))
    numbers.append(num)
largest = max(numbers)
result = numbers.remove(largest)
second_largest = max(numbers)
print("Largest:", largest)
print("Second Largest:", second_largest)
