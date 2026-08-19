import csv

# Dictionary to store grade frequency
grade_count = {}

# Read student data from CSV
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        grade = row["Grade"]

        if grade in grade_count:
            grade_count[grade] += 1
        else:
            grade_count[grade] = 1

# Display results
print("Grade Frequency:")
for grade, count in grade_count.items():
    print(f"{grade}: {count}")

# Write summary to output file
with open("summary.txt", "w") as file:
    file.write("Student Grade Summary\n")
    file.write("=====================\n")

    for grade, count in grade_count.items():
        file.write(f"{grade}: {count}\n")

print("\nSummary saved successfully to summary.txt")