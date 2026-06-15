def get_float(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            return "Invalid number"
    

num_people = int(input("How many people are in the group: ").strip())
names =[]
for i in range(num_people):
    name = input(f"Enter the name of person #{i+1}: ").strip()
    names.append(name)

total_bill = get_float("Enter total bill amount: ")

share = round(total_bill / num_people,2)
print(f"\nEach person owes: {share}")

for name in names:
    print(f"{name} owes {share}")