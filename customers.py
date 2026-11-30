#Reflection
#1 When something is potional and not needed it is better to use get(). 
# When the information is crucial bracket notation is better.
#2 It reminds me of SUMIF summaries. Python scales a lot easier for large datasets.

#Exercise 1

customer = {
    "name" : "leighton",
    "email" : "leighton@aol.com",
    "tier" : "gold",
    "ytd_spend" : 1000,
    }
print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)

#Exercise 2

customer["phone"] = "111-2222"
print(customer)

customer["tier"] = "platinum"
print(customer)

del customer["email"]
print(customer)

#Exercise 3

print(customer.get("email", "no email on file"))

try:
    print(customer["email"])
except KeyError:
    print("KeyError: 'email' does not exist in customer.")

#Exercise 4

for key, value in customer.items():
    print(f"{key}: {value}")

for key in customer:
    print(f"{key}: {customer[key]}")
#Not usting .items() only updates the key and not the value.

#Exercise 5

tier_discounts = {
    "bronze": 0,
    "silver": 0.05,
    "gold": 0.10,
    "platinum": 0.15,
}

tier = customer["tier"]
discount = tier_discounts.get(tier, 0)
final_price = 200 * (1 - discount)

print(f"Tier: {tier} Discount: {discount:.0%} Final Price: ${final_price:.2f}")

#Exercise 6

dict1 = {"name": "Bryce", "tier": "platinum"}
dict2 = {"name": "Booker", "tier": "silver"}
dict3 = {"name": "Anthony", "tier": "bronze"}

customers = [dict1, dict2, dict3]

for c in customers:
    tier = c.get("tier", "bronze")
    discount_amount = 300 * tier_discounts.get(tier, 0)
    print(f"{c['name']} {tier} ${discount_amount:.2f}")

#Exercise 7

catalog = {
    "Widget A": {"price": 9.99, "stock": 50},
    "Gadget C": {"price": 49.99, "stock": 0},
}
for item_name, info in catalog.items():
    if info.get("stock", 0) < 20:
        print(f"LOW STOCK: {item_name}")

#Exercise 8

transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
]

totals = {}
for transaction in transactions:
    region = transaction["region"]
    totals[region] = totals.get(region, 0) + transaction["amount"]

for region in sorted(totals):
    print(f"{region}: {totals[region]}")