#Number Analyser
pos = 0
zero = 0
neg = 0
for i in range(1, 6):
    num = int(input(f"Enter number {i}:"))
    if num > 0:
        pos += 1
    elif num == 0:
        zero += 1
    else:
        neg += 1
print("Positive:", pos)
print("Zero:", zero)
print("Nagative:", neg)