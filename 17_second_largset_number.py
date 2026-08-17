#Find the Second Largest Number
old_list = []
for i in range(1, 8):
    n = int(input(f"Number {i}:"))
    old_list.append(n)
new_list = []
for i in old_list:
    if i not in new_list:
        new_list.append(i)
largest = max(new_list)
remove = new_list.remove(largest)
second_largest = max(new_list)
print("Largest:", largest)
print("Second largest:", second_largest)


