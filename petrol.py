
price = float(input("Price of Petrol (/ltr): "))
quantity = int(input("Quantity of Petrol (/ltr): "))
fuel_type = input("Petrol/Diesel: ")

total_fuel_cost = price * quantity

print(f"{fuel_type}: {price} | Total: {total_fuel_cost:.2f}")
print(f"Type: {fuel_type}")
