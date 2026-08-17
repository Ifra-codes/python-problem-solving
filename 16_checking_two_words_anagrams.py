#Checking If two words are Anagrams
word1 = input("Word1 :")
word2 = input("Word2 :")
store1 = {}
store2 = {}
for ch in word1:
    if ch in store1:
        store1[ch] = store1[ch] + 1
    else:
         store1[ch] = 1
for ch in word2:
    if ch in store2:
        store2[ch] = store2[ch] + 1
    else:
         store2[ch] = 1    
if store1 == store2:
    print("Anagram")  
else:
    print("Not an Anagram!")
