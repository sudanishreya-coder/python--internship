students = {
    "Rahul": 85,
    "Amit": 90,
    "Priya": 95,
    "Neha": 80,
    "Raj": 75
}

total = sum(students.values())
average = total / len(students)

topper = max(students, key=students.get)

print("Student Marks:")
for name, marks in students.items():
    print(name, ":", marks)

print("Average Marks:", average)
print("Topper:", topper)
print("Highest Marks:", students[topper])