#Count Number Frequency
numbers = {}
for i in range(1, 6):
    num = int(input(f"Number {i}:"))
    if num in numbers:
        numbers[num] = numbers[num] + 1
    else:
        numbers[num] = 1
print(numbers)