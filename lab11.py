customer = {
    "name": "Alice",
    "email": "alice@example.com",
    "tier": "gold",
    "ytd_spend": 1250.00,
}
print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)
 

customer["phone"] = "555-0100"
print(customer)
customer["tier"] = "platinum"
print(customer)
del customer["email"]
print(customer)
 

print(customer.get("email", "no email on file"))
try:
    print(customer["email"])
except KeyError as error:
    print(f"KeyError: {error}")
 
 

for key, value in customer.items():
    print(f"{key}: {value}")
 

for key in customer:
    print(key)
 
 

tier_discounts = {"bronze": 0, "silver": .05, "gold": .10, "platinum": .15}
purchase = 200
discount = tier_discounts.get(customer["tier"], 0)
final_price = purchase * (1 - discount)
print(f"Tier: {customer['tier']}")
print(f"Discount: {discount:.0%}")
print(f"Final price: ${final_price:.2f}")
 
 

customers = [
    {"name": "Alice", "tier": "platinum"},
    {"name": "Bob", "tier": "silver"},
    {"name": "Carmen", "tier": "gold"},
]
for person in customers:
    amount_off = 300 * tier_discounts.get(person["tier"], 0)
    print(f"{person['name']} ({person['tier']}): ${amount_off:.2f} off")
 
 

catalog = {
    "Widget A": {"price": 9.99, "stock": 150},
    "Gadget C": {"price": 49.99, "stock": 8},
}
for product, details in catalog.items():
    if details["stock"] < 20:
        print(f"LOW STOCK: {product} ({details['stock']} left)")
 
 

transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
]
summary = {}
for transaction in transactions:
    region = transaction["region"]
    summary[region] = summary.get(region, 0) + transaction["amount"]
 
for region in sorted(summary):
    print(f"{region}: {summary[region]}")