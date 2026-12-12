# exercise 6 dictionaries

with open ("rosalind_ini6.txt") as f:
    words = f.read().split()
    count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1
        
for word in count:
            print(word, count[word])