import pulp as pl

WATER = 100
SUGAR = 50
LEMON_JUICE = 30
FRUIT_PUREE = 40

model = pl.LpProblem("Drink_Production_Optimization", pl.LpMaximize)
lemonade = pl.LpVariable("Lemonade", lowBound=0, cat=pl.LpInteger)
juice = pl.LpVariable("Fruit_Juice", lowBound=0, cat=pl.LpInteger)
model += lemonade + juice, "Total_Products"

model += 2 * lemonade + 1 * juice <= WATER, "Water_Constraint"
model += 1 * lemonade <= SUGAR, "Sugar_Constraint"
model += 1 * lemonade <= LEMON_JUICE, "Lemon_Juice_Constraint"
model += 2 * juice <= FRUIT_PUREE, "Fruit_Puree_Constraint"

model.solve(pl.PULP_CBC_CMD(msg=False))

print("Status:", pl.LpStatus[model.status])
print("Lemonade:", int(pl.value(lemonade)))
print("Fruit Juice:", int(pl.value(juice)))
print("Total:", int(pl.value(lemonade) + pl.value(juice)))

L = int(pl.value(lemonade))
J = int(pl.value(juice))
print("\nResource usage:")
print(f"Water used: {2*L + 1*J} / {WATER}")
print(f"Sugar used: {1*L} / {SUGAR}")
print(f"Lemon juice used: {1*L} / {LEMON_JUICE}")
print(f"Fruit puree used: {2*J} / {FRUIT_PUREE}")