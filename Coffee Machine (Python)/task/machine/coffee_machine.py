class CoffeeMachine:
    """
    Represents a coffee machine that operates as a state machine.
    All user interaction is handled through the single `handle_input` method.
    """

    def __init__(self):
        """Initializes the coffee machine with supplies and initial state."""
        self.water = 400
        self.milk = 540
        self.beans = 120
        self.cups = 9
        self.money = 550
        # The 'state' determines how the next input is interpreted.
        self.state = 'main_menu'

    def start(self):
        """Prints the initial prompt to the user."""
        print("Write action (buy, fill, take, remaining, exit):")

    def handle_input(self, user_input):
        """
        Processes a line of input from the user based on the current state.
        Returns False if the machine should be turned off, otherwise True.
        """
        if self.state == 'main_menu':
            if user_input == "buy":
                self.state = 'choosing_coffee'
                print("\nWhat do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:")
            elif user_input == "fill":
                self.state = 'filling_water'
                print("\nWrite how many ml of water you want to add:")
            elif user_input == "take":
                self._take_money()
                self._prompt_for_action()
            elif user_input == "remaining":
                self._display_state()
                self._prompt_for_action()
            elif user_input == "exit":
                return False  # Signal to the main loop to terminate
            else:
                print("Invalid action.")
                self._prompt_for_action()

        elif self.state == 'choosing_coffee':
            self._buy_coffee(user_input)
            self.state = 'main_menu'
            self._prompt_for_action()

        elif self.state == 'filling_water':
            try:
                self.water += int(user_input)
                self.state = 'filling_milk'
                print("Write how many ml of milk you want to add:")
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif self.state == 'filling_milk':
            try:
                self.milk += int(user_input)
                self.state = 'filling_beans'
                print("Write how many grams of coffee beans you want to add:")
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif self.state == 'filling_beans':
            try:
                self.beans += int(user_input)
                self.state = 'filling_cups'
                print("Write how many disposable cups you want to add:")
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif self.state == 'filling_cups':
            try:
                self.cups += int(user_input)
                self.state = 'main_menu'
                self._prompt_for_action()
            except ValueError:
                print("Invalid input. Please enter a number.")

        return True  # Signal to the main loop to continue

    def _prompt_for_action(self):
        """Helper method to print the main action prompt."""
        print("\nWrite action (buy, fill, take, remaining, exit):")

    def _display_state(self):
        """Prints the current inventory of the coffee machine."""
        print("\nThe coffee machine has:")
        print(f"{self.water} ml of water")
        print(f"{self.milk} ml of milk")
        print(f"{self.beans} g of coffee beans")
        print(f"{self.cups} disposable cups")
        print(f"${self.money} of money")

    def _take_money(self):
        """Gives out the money from the machine and resets the amount."""
        print(f"\nI gave you ${self.money}")
        self.money = 0

    def _buy_coffee(self, choice):
        """Private method to handle the logic of buying a coffee."""
        if choice == 'back':
            return  # Simply returns to the main menu

        recipes = {
            '1': {'name': 'espresso', 'water': 250, 'milk': 0, 'beans': 16, 'cost': 4},
            '2': {'name': 'latte', 'water': 350, 'milk': 75, 'beans': 20, 'cost': 7},
            '3': {'name': 'cappuccino', 'water': 200, 'milk': 100, 'beans': 12, 'cost': 6}
        }

        if choice not in recipes:
            print("Invalid coffee choice.")
            return

        recipe = recipes[choice]
        if self.water < recipe['water']:
            print("Sorry, not enough water!")
        elif self.milk < recipe['milk']:
            print("Sorry, not enough milk!")
        elif self.beans < recipe['beans']:
            print("Sorry, not enough coffee beans!")
        elif self.cups < 1:
            print("Sorry, not enough disposable cups!")
        else:
            print("I have enough resources, making you a coffee!")
            self.water -= recipe['water']
            self.milk -= recipe['milk']
            self.beans -= recipe['beans']
            self.cups -= 1
            self.money += recipe['cost']


# --- Program Execution ---
if __name__ == "__main__":
    machine = CoffeeMachine()
    machine.start()  # Display the first prompt

    # The main loop now only handles getting input and calling the handler.
    while True:
        user_input = input()
        if not machine.handle_input(user_input):
            break  # Exit the loop if the handler returns False