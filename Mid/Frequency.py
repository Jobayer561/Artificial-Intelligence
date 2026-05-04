num = [3,5,3,7,9,5,3]
freq = {}

for n in num:
  if n in freq:
    freq[n] += 1
  else:
    freq[n] = 1

print(freq)