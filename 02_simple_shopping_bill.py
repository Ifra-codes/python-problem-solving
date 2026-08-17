#Simple Shopping Bill
total = 0
for i in range(1, 4):
    price = int(input(f"Price {i}:"))
    total = total + price
if total >= 1000:
    discount = total / 10
    final_amount = total - discount
else:
    final_amount = total
print("Expected:")
print("Total:", total)
print("Final Amount to Pay:", final_amount)
