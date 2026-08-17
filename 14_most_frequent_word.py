#Find Most Frequent Word
sentences = input("Sentence:").lower()
sentence = sentences.split()
most = {}
for word in sentence:
    if word in most:
        most[word] = most[word] + 1
    else:
        most[word] = 1
high = max(most.values())

for key, value in most.items():
    if value == high:
        print("Most Frequent Word:", key)
        print("Count:", value)
        break