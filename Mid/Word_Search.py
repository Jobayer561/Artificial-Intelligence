text = "machine learning is interesting"
word = "learning"
words = text.split()
index = 0

for w in words:
    if w == word:
        break
    index += len(w) + 1
print(index)