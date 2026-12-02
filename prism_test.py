import logging

logging.basicConfig(level=logging.INFO)


def calculate_total(price, quantity):
    return price * quantity


def main():
    total = calculate_total(100, 3)
    logging.info("Total: %s", total)


if __name__ == "__main__":
    main()
