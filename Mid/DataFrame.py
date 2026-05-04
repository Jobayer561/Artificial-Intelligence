import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Marks': [85, 72, 90, 65, 78]
}
df = pd.DataFrame(data)

print("Student DataFrame:")
print(df)

average_marks = df['Marks'].mean()
print(f"\nAverage Marks: {average_marks:.2f}")

students_above_75 = df[df['Marks'] > 75]['Name']
print("\nStudents with marks greater than 75:")
print(students_above_75.to_list())