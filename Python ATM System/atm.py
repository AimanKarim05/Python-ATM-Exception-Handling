class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    @property
    def get_balance(self):
        return self.__balance

    def display_info(self):
        print(self.name, self.__balance)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

        self.__balance = self.__balance + amount
        print("Deposit successful")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        elif amount > self.__balance:
            raise ValueError("Amount cannot be greater than balance")
        else:
            self.__balance = self.__balance - amount
            print("Withdrawal successful")

def main():
    account = BankAccount("Aiman", 500)
    print("Welcome to the ATM\nAccount holder name:", account.name,)
    while True:
        print("\n1. Check balance")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: ")) 
            if choice <= 0 or choice > 4:
                raise ValueError("choice must be a number and within the list")
            elif choice == 1:
                print("Account Balance:", account.get_balance)
            elif choice == 2:
                amount = int(input("Enter deposit amount: "))
                account.deposit(amount) 
            elif choice == 3:
                amount = int(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            elif choice == 4:
                print("Thank you for your time")
                break
            else:
                print("Invalid command") 

        except ValueError as e:
            print(e)
main()      
