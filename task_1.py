# Variables and Data Types

a = 10
b = 10.5
c = "Python"
d = [1, 2, 3]
e = {"name": "Arun", "age": 25}
f = {1, 2, 3}
g = (10, 20, 30)

print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))
print(f, type(f))
print(g, type(g))


# Sales Report Basics

sales = [12000, 0, 8500, 15000, -200, 9800]

total = 0

for x in sales:
    if x <= 0:
        print(f"Skipped invalid value {x}")
        continue

    total += x
    print(f"Added {x} total {total}")

    if total > 30000:
        break

if total > 30000:
    print(f"Target reached. Stopped at {total}")
elif total == 30000:
    print("Target reached")
else:
    print("Target not reached")
