name = "KTax"
values = [12, 24, 36, 48]

def describe(items):
    average = sum(items) / len(items)
    return min(items), max(items), average

low, high, average = describe(values)

print(f"Welcome to {name}!")
print(f"Values: {values}")
print(f"Minimum: {low}")
print(f"Maximum: {high}")
print(f"Average: {average:.1f}")
