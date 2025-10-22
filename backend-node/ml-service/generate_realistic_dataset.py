import pandas as pd
import random

data = []

# Generate 500 sample users
for _ in range(500):
    totalIncome = random.randint(3000, 10000)
    totalExpenses = random.randint(1000, totalIncome - 500)
    age = random.randint(20, 60)
    dependents = random.randint(0, 4)
    riskTolerance = random.choice(["low", "medium", "high"])

    # Create savingsPlan influenced by riskTolerance, age, dependents
    base_savings = totalIncome - totalExpenses
    # Adjust savings: more dependents -> less savings, high riskTolerance -> higher savings
    adjustment = 0
    if riskTolerance == "low":
        adjustment -= random.randint(100, 500)
    elif riskTolerance == "high":
        adjustment += random.randint(100, 500)

    adjustment -= dependents * random.randint(50, 200)  # dependents reduce savings
    adjustment += (30 - age) * random.randint(-20, 20)   # younger people may save less or more

    savingsPlan = max(0, base_savings + adjustment)

    data.append([totalIncome, totalExpenses, age, dependents, riskTolerance, savingsPlan])

# Save to CSV
df = pd.DataFrame(data, columns=["totalIncome", "totalExpenses", "age", "dependents", "riskTolerance", "savingsPlan"])
df.to_csv("historical_transactions.csv", index=False)

print("Realistic dataset generated successfully!")
