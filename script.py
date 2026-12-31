marks = int(input("Enter your Marks: "))
grade = ["F", "D", "C", "B", "A", "Ex"][min(max((marks - 40) // 10, 0), 5)]
print("Grade is:", grade)