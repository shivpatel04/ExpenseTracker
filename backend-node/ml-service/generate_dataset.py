import pandas as pd
import random

data = []

for _ in range(100):  # 100 sample users
    totalIncome = random.randint(3000, 10000)
    totalExpenses = random.randint(1000, totalIncome - 500)
    age = random.randint(20, 60)
    dependents = random.randint(0, 4)
    riskTolerance = random.choice(["low", "medium", "high"])
    savingsPlan = totalIncome - totalExpenses
    data.append([totalIncome, totalExpenses, age, dependents, riskTolerance, savingsPlan])

df = pd.DataFrame(data, columns=["totalIncome", "totalExpenses", "age", "dependents", "riskTolerance", "savingsPlan"])
df.to_csv("historical_transactions.csv", index=False)

print("CSV file created successfully!")