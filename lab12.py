import csv
with open("data/sales.csv", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
with open("data/sales.csv", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    print(header)
    rows = list(reader)

for row in rows:
    print(row)


revenue = 0
for row in rows:
    price = float(row[1])
    quantity = int(row[2])
    total = price * quantity
    revenue += total
    print(f"{row[0]}: {quantity} units × ${price:.2f} = ${total:.2f}")
print(f"Total revenue: ${revenue:.2f}")


written = 0
with open("data/cleaned.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Product", "Price", "Qty", "Total"])
    for row in rows:
        total = float(row[1]) * int(row[2])
        if total > 100:
            writer.writerow([row[0], row[1], row[2], f"{total:.2f}"])
            written += 1
print(f"Wrote {written} of {len(rows)} rows")

dict_revenue = 0
summary = {}
with open("data/sales.csv", newline="") as f:
    for row in csv.DictReader(f):
        name = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])
        total = price * quantity
        dict_revenue += total
        print(f"{name}: {quantity} units * ${price:.2f} = ${total:.2f}")
        summary[name] = summary.get(name, 0) + total
print(f"Total revenue: ${dict_revenue:.2f}")


for name in sorted(summary):
    print(f"{name}: ${summary[name]:.2f}")


from datetime import datetime

with open("data/run_log.txt", "a") as f:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    f.write(f"{timestamp} - Total revenue: ${revenue:.2f}\n")