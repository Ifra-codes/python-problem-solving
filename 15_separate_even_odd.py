#Separate Even and Odd Numbers
store = []
for i in range(1, 11):
    num = int(input(f"Number {i}:"))
    store.append(num)
even = []
odd = []
for i in store:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print("Even List:", even)
print("Odd List:", odd)