#Find the First Non-Repeating Character
word = input("Enter a word:").lower()
repeat = {}
for ch in word:
    if ch in repeat:
        repeat[ch] = repeat[ch] + 1
    else:
        repeat[ch] = 1
for ch in word:
 if repeat[ch] == 1:
    print(ch)
    break
else:
   print("No Non-repeating Characters!")