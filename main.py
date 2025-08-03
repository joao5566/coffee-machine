import data

machine_balance = 2.0  # Total money inside the machine
user_balance = 0.0     # Total money inserted by the user


def get_resources():
    """
    Returns the current available ingredients from the machine.
    """
    resources = {}
    resources["water"] = data.resources["water"]
    resources["milk"] = data.resources["milk"]
    resources["coffee"] = data.resources["coffee"]
    return resources


def print_report():
    """
    Displays the current status of the machine's resources and money.
    """
    print("Current machine resources:")
    print(f"Water: {get_resources()['water']}ml")
    print(f"Milk: {get_resources()['milk']}ml")
    print(f"Coffee: {get_resources()['coffee']}g")
    print(f"Money: ${machine_balance}")


def process_coins():
    """
    Asks the user to insert coins and returns the total monetary value.
    """
    print("Please insert coins:")
    quarters = float(input("How many quarters ($0.25): "))
    dimes = float(input("How many dimes ($0.10): "))
    nickels = float(input("How many nickels ($0.05): "))
    pennies = float(input("How many pennies ($0.01): "))

    total = (0.25 * quarters) + (0.10 * dimes) + (0.05 * nickels) + (0.01 * pennies)
    return round(total, 2)


def get_coffee_ingredients(coffee_name):
    """
    Receives a coffee name and returns the required ingredients to make it.
    """
    ingredients = {"water": 0, "milk": 0, "coffee": 0}

    if "water" in data.MENU[coffee_name]["ingredients"]:
        ingredients["water"] = data.MENU[coffee_name]["ingredients"]["water"]
    if "milk" in data.MENU[coffee_name]["ingredients"]:
        ingredients["milk"] = data.MENU[coffee_name]["ingredients"]["milk"]
    if "coffee" in data.MENU[coffee_name]["ingredients"]:
        ingredients["coffee"] = data.MENU[coffee_name]["ingredients"]["coffee"]

    return ingredients


def has_sufficient_ingredients(coffee_name):
    """
    Returns True if all required ingredients are available, else prints the missing item and returns False.
    """
    required = get_coffee_ingredients(coffee_name)
    available = get_resources()

    for item in required:
        if required[item] > available[item]:
            print(f"Sorry, there is not enough {item}.")
            return False
    return True


def make_coffee(coffee_name):
    """
    Deducts the required ingredients from the machine's resources.
    """
    required = get_coffee_ingredients(coffee_name)

    if "water" in data.MENU[coffee_name]["ingredients"]:
        data.resources["water"] -= required["water"]
    if "milk" in data.MENU[coffee_name]["ingredients"]:
        data.resources["milk"] -= required["milk"]
    if "coffee" in data.MENU[coffee_name]["ingredients"]:
        data.resources["coffee"] -= required["coffee"]


def handle_payment(coffee_name):
    """
    Handles the transaction logic:
    - Checks if user inserted enough money.
    - Gives change if overpaid.
    - Adds the money to the machine if successful.
    """
    global user_balance, machine_balance

    cost = data.MENU[coffee_name]["cost"]
    change = round(user_balance - cost, 2)

    if user_balance >= cost:
        make_coffee(coffee_name)
        print(f"Here is your {coffee_name}. Enjoy!")
        if change > 0:
            print(f"Here is your change: ${change}")
        machine_balance += cost
        user_balance = 0
    else:
        print(f"Sorry, that's not enough money. Refunding ${user_balance}")
        user_balance = 0


# === Main loop ===
running = True

while running:
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()
    #print(f"Debug resources: {data.resources}")
    #print(f"User balance: ${user_balance}")

    if choice == "report":
        print_report()
    elif choice == "off":
        running = False
    elif choice in data.MENU:
        if has_sufficient_ingredients(choice):
            user_balance = process_coins()
            handle_payment(choice)
        else:
            print("Unable to proceed. Please refill the machine.")
    else:
        print("Invalid choice.")
