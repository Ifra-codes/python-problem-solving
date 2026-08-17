#Word Frequency Count
sentence = input("Enter a Sentence:").lower()
word = sentence.split()
count = {}
for i in word:
    if i in count:
        count[i] = count[i] + 1
    else:
        count[i] = 1
print(count)