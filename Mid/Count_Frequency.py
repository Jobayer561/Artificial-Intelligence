from collections import Counter

numbers = [3, 5, 3, 7, 9, 5, 3]

frequency = Counter(numbers)

for num, count in frequency.items():
    print(f"Number {num} appears {count} times.")