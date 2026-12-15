def calculate_total(price, quantity):
    return price * quantity


def is_even(number):
    return number % 2 == 0


def main():
    item_price = 4.50
    item_quantity = 3
    total = calculate_total(item_price, item_quantity)

    print(f"Total for {item_quantity} items: ${total:.2f}")
    print(f"Is 12 even? {is_even(12)}")
    print(f"Is 7 even? {is_even(7)}")


if __name__ == "__main__":
    main()
