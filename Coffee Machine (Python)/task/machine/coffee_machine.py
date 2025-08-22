class CoffeeMachine:
    """A simple coffee machine simulator."""

    def __init__(self):
        # Initial resources
        self.water = 400
        self.milk = 540
        self.beans = 120
        self.cups = 9
        self.money = 550
        self.running = True

    def process(self, user_input: str):
        """Handle user commands."""
        if user_input == "buy":
            self.buy()
        elif user_input == "fill":
            self.fill()
        elif user_input == "take":
            self.take()
        elif user_input == "remaining":
            self.print_status()
        elif user_input == "exit":
            self.running = False

    def buy(self):
        """Handle coffee purchase."""
        choice = input("What do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:\n")

        if choice == "back":
            return

        if choice == "1":  # espresso
            needed = {"water": 250, "milk": 0, "beans": 16, "cups": 1, "money": 4}
        elif choice == "2":  # latte
            needed = {"water": 350, "milk": 75, "beans": 20, "cups": 1, "money": 7}
        elif choice == "3":  # cappuccino
            needed = {"water": 200, "milk": 100, "beans": 12, "cups": 1, "money": 6}
        else:
            return

        if self.water < needed["water"]:
            print("Sorry, not enough water!")
            return
        if self.milk < needed["milk"]:
            print("Sorry, not enough milk!")
            return
        if self.beans < needed["beans"]:
            print("Sorry, not enough coffee beans!")
            return
        if self.cups < 1:
            print("Sorry, not enough cups!")
            return

        self.water -= needed["water"]
        self.milk -= needed["milk"]
        self.beans -= needed["beans"]
        self.cups -= needed["cups"]
        self.money += needed["money"]
        print("I have enough resources, making you a coffee!")

    def fill(self):
        """Handle filling process with direct input."""
        self.water += int(input("Write how many ml of water you want to add:\n"))
        self.milk += int(input("Write how many ml of milk you want to add:\n"))
        self.beans += int(input("Write how many grams of coffee beans you want to add:\n"))
        self.cups += int(input("Write how many disposable cups you want to add:\n"))

    def take(self):
        """Give money to the user."""
        print(f"I gave you ${self.money}")
        self.money = 0

    def print_status(self):
        """Print current resources."""
        print("The coffee machine has:")
        print(f"{self.water} ml of water")
        print(f"{self.milk} ml of milk")
        print(f"{self.beans} g of coffee beans")
        print(f"{self.cups} disposable cups")
        print(f"${self.money} of money")


# --- Main loop ---
machine = CoffeeMachine()
while machine.running:
    action = input("Write action (buy, fill, take, remaining, exit):\n")
    machine.process(action)
