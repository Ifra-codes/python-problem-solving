#Find the Common Numbers
list1 = []
list2 = []
print("List1:")
for i in range(1,6):
    num = int(input(f"Number{i}:"))
    list1.append(num)
print("List2:")
for i in range(1,6):
    numb = int(input(f"Number{i}:"))
    list2.append(numb)
new = []
for i in list1:
    for n in list2:
        if i==n:
            new.append(i)
print("Common Numbers:",new)