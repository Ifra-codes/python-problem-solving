#Remove Duplicates
duplicates = []
for i in range(1, 6):
    num = int(input(f"Enter Number {i}:"))
    duplicates.append(num)
print("Original List:",duplicates)   
new_list = []
for i in duplicates:
    if i in new_list:

        pass
    else:
        new_list.append(i)
print("Altered List:",new_list)
