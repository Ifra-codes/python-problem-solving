#Vowel Counter
vowels = 0
consonants = 0
sentence = input("Enter a sentence:")
for ch in sentence.lower():
    if ch.isspace():
        pass
    elif ch in 'aeiou':
        vowels += 1
    else:
        consonants +=1
print("Vowels:", vowels)
print("Consonants:", consonants)