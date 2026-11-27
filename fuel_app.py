def calculate_fuel_cost(fuel_type, quantity, price):
    if fuel_type.lower() not in ["petrol", "diesel"]:
        raise ValueError("Invalid fuel type")

    if quantity <= 0 or price <= 0:
        raise ValueError("Quantity and price must be positive")

    total = quantity * price

    return {
        "fuel_type": fuel_type.title(),
        "quantity": quantity,
        "price": price,
        "total": round(total, 2)
    }


def main():
    fuel = input("Enter fuel type (Petrol/Diesel): ")
    quantity = float(input("Enter quantity in litres: "))
    price = float(input("Enter price per litre: "))

    bill = calculate_fuel_cost(fuel, quantity, price)

    print("\n----- FUEL BILL -----")
    print("Fuel Type:", bill["fuel_type"])
    print("Quantity:", bill["quantity"], "Litres")
    print("Price per litre: Rs.", bill["price"])
    print("Total Cost: Rs.", bill["total"])


if __name__ == "__main__":
    main()