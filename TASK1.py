import csv

file_path = "titanic.csv" 

# Load CSV and print first 10 rows
with open(file_path, 'r') as file:
    reader = list(csv.reader(file))
    print("First 10 rows:\n")
    for row in reader[:10]:
        print(row)

# Count total passengers and total survived
total_passengers = 0
total_survived = 0

header = reader[0]
survived_index = header.index("Survived")

for row in reader[1:]:
    total_passengers += 1
    if row[survived_index] == '1':
        total_survived += 1

print("\nTotal Passengers:", total_passengers)
print("Total Survived:", total_survived)