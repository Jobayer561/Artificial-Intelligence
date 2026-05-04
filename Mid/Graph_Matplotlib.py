import matplotlib.pyplot as plt
hours = [1,2,3,4,5,6]
marks = [50,55,60,65,70,80]

plt.plot(hours,marks,marker="o")

plt.xlabel("Hours")
plt.ylabel("Marks")
plt.title("Hours vs Marks")

plt.show()