customers = ["Ahmed", "Sara", "Omar", "Mona","Ali", "Nour", "Youssef", "Hana","Khaled", "Mariam", "Hassan", "Laila"]
scores = [91, 45, 78, 66, 88, 30,72, 95, 51, 60, 84, 39]
risk_levels = []

for name, score in zip(customers, scores):
    if score >= 85:
        risk_levels.append("High")
    elif score >= 60:
        risk_levels.append("Medium")
    else:
        risk_levels.append("Low")

high=0
medium=0
low=0
total=0

for score, risk in zip(scores, risk_levels):
    if risk == "High":
        high += 1
    elif risk == "Medium":
        medium += 1
    else:
        low += 1
    total += score

average = total / len(scores)

best_score = scores[0]
worst_score = scores[0]
best_name = customers[0]
worst_name = customers[0]

for name, score in zip(customers, scores):
    if score < best_score:
        best_score = score
        best_name = name
    if score > worst_score:
        worst_score = score
        worst_name = name

# Display Report
while True:
    print("\n========== MENU ==========")
    print("1.Show All Customers")
    print("2.Search for a Customer")
    print("0.Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        print("\n========== CUSTOMER RISK REPORT ==========")
        print("Name       Score    Risk")
        print("------------------------------------------")
        for name, score, risk in zip(customers, scores, risk_levels):
            print(f"{name:<10} {score:<8} {risk}")
        print("\n=============== SUMMARY ================")
        print("High Risk:", high)
        print("Medium Risk:", medium)
        print("Low Risk:", low)
        print(f"Average Score: {average:.2f}")
        print("Best Customer:", best_name, "(", best_score, ")")
        print("Worst Customer:", worst_name, "(", worst_score, ")")
    elif choice == "2":
        search = input("Enter customer name: ")
        found = False
        for name, score, risk in zip(customers, scores, risk_levels):
            if name.lower() == search.lower():
                print("Name:", name)
                print("Score:", score)
                print("Risk:", risk)
                found = True
                break
        if found == False:
            print("Customer not found")
    elif choice == "0":
        print("Goodbye")
        break
    else:
        print("Invalid choice")