import csv

# Open a new CSV file in write mode
with open('output.csv', mode='w', newline='') as file:
    writer = csv.writer(file)

    # Write header row
    writer.writerow(['Name', 'Age'])

    # Write data row
    writer.writerow(['Alice', 30])

print("CSV file 'output.csv' created successfully!")
