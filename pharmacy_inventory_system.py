"""
Smart Pharmacy Inventory and Sales System
Author: Maria7-devloper
"""

def get_non_negative_int(prompt):
    """Read an integer that cannot be negative."""
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            print("Invalid input: enter zero or a positive whole number.")
        except ValueError:
            print("Invalid input: please enter a whole number.")


def get_positive_int(prompt):
    """Read a positive integer."""
    while True:
        value = get_non_negative_int(prompt)
        if value > 0:
            return value
        print("Please enter a number greater than zero.")


def get_non_negative_float(prompt):
    """Read a number that cannot be negative."""
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Invalid input: value cannot be negative.")
        except ValueError:
            print("Invalid input: please enter a valid number.")


def main():
    print("=" * 52)
    print("          SMART PHARMACY INVENTORY AND SALES")
    print("=" * 52)

    medicine_count = get_positive_int("How many medicines will you process? ")

    total_revenue = 0.0       # Accumulator for all medicine sales.
    restock_count = 0         # Counter for medicines with fewer than 10 units.
    processed_count = 0

    for medicine_number in range(1, medicine_count + 1):
        print(f"\n--- Medicine {medicine_number} of {medicine_count} ---")

        while True:
            medicine_name = input("Medicine name: ").strip()
            if medicine_name:
                break
            print("Medicine name cannot be empty.")

        stock = get_non_negative_int("Available stock: ")
        price = get_non_negative_float("Price per unit (Rs.): ")

        # Do not allow a sale larger than the available stock.
        while True:
            quantity_sold = get_non_negative_int("Quantity sold: ")
            if quantity_sold <= stock:
                break
            print(f"Insufficient stock. Maximum quantity available is {stock}.")

        sale_amount = price * quantity_sold
        remaining_stock = stock - quantity_sold

        total_revenue += sale_amount
        processed_count += 1

        if remaining_stock < 10:
            print("LOW-STOCK WARNING: This medicine needs restocking.")
            restock_count += 1
        else:
            print("Stock status: Sufficient stock.")

        print(f"Medicine              : {medicine_name}")
        print(f"Sale amount           : Rs. {sale_amount:,.2f}")
        print(f"Remaining stock       : {remaining_stock}")

    print("\n" + "=" * 52)
    print("                  DAILY SALES REPORT")
    print("=" * 52)
    print(f"Medicines processed   : {processed_count}")
    print(f"Total revenue         : Rs. {total_revenue:,.2f}")
    print(f"Medicines to restock  : {restock_count}")
    print("=" * 52)


if __name__ == "__main__":
    main()
