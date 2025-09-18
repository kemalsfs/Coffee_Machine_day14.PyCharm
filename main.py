import menu
is_on = True

resources = {
    "water": 600,
    "milk": 400,
    "coffee": 100,
}

money = 1.50


def report():
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${money}")


def check_resources(coffee):
    for item in coffee:
        if coffee[item] > resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True


def process_coins(cost, mny):
    print("Please insert coins.")
    total = input("How many quarters? ")
    if total == "n":
        exit()
    else:
        total = int(total) * 0.25
    total += int(input("How many dimes? ")) * 0.10
    total += int(input("How many nickels? ")) * 0.05
    total += int(input("How many pennies? ")) * 0.01
    if total < cost:
        print("Coins returned.")
        print(f"Sorry, that's not enough, please inherit at least ${cost} or write 'n' to leave. ")
        return process_coins(cost, mny)
    mny += total
    return total


def make_coffee(drink_name, order_ingredients):
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name} ☕️. Enjoy!")


def charge(pay, price, mny):
    the_charge = pay - price
    print(f"Here's your charge! ${the_charge.__round__(2)}")
    mny -= the_charge.__round__(2)


def add_resources():
    item = input("Which item will you put to the machine sir? ")
    resources[item] += int(input("How much are you adding sir master, please? "))


while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino): ")
    if choice == "off":
        is_on = False
    elif choice == "report":
        report()
    elif choice == "resource":
        add_resources()
    else:
        drink = menu.MENU[choice]
        if check_resources(drink["ingredients"]):
            payment = process_coins(drink["price"], money)
            make_coffee(choice, drink["ingredients"])
            if payment > drink["price"]:
                charge(payment, drink["price"], money)
