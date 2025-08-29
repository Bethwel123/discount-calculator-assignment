def calculate_discount(price, discount_percent):
    """Calculate the final price after applying discount if >= 20%."""
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    else:
        return price


if __name__ == "__main__":
    try:
        price = float(input("Enter the original price: "))
        discount_percent = float(input("Enter the discount percentage: "))

        final_price = calculate_discount(price, discount_percent)

        if discount_percent >= 20:
            print(f"Final price after discount: {final_price}")
        else:
            print(f"No discount applied. Final price: {final_price}")
    except ValueError:
        print("Please enter valid numeric values for price and discount percentage.")