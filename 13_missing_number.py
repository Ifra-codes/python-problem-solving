#Finding The Missing Number
numbers = [1, 2, 3, 4, 5, 7, 8, 9, 10]
expected_res = sum(range(1, 11))
actual_res = sum(numbers)
missing = expected_res - actual_res
print("Missing Number:", missing)
