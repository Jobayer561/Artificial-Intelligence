numbers = []

for i in range(5):
  num = int(input("Enter a number: "))
  numbers.append(num)
large = numbers[0]
for num in numbers:
  if num > large:
    large = num
print("The largest number is:", large)


