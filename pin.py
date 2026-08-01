class Account:
    def __init__(self, owner, pin):
        self.owner = owner
        self.__pin = pin

    def show_pin_status(self):
        print("PIN is stored securely.")

    def check_pin(self, pin):
        print(pin == self.__pin)

    def set_pin(self, new_pin):
        if len(new_pin) == 4 and new_pin.isdigit():
            self.__pin = new_pin
            print("PIN updated.")
        else:
            print("PIN must be four digits.")

    def __str__(self):
        return "Account owner: " + self.owner

my_account = Account("Eliza", "1234")

print(my_account)
my_account.show_pin_status()
my_account.__pin = "9999"