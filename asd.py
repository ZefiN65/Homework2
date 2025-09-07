# from random import randint
# class Die:
#     def __init__(self,sides):
#         self.sides = sides
#     def roll(self):
#         current_value = randint(1,self.sides)
#         return current_value
from gg import Transaction
class BankAccount:
    def __init__(self, account_number, account_holder, initial_balance):
        self.account_number = account_number
        self.initial_balance = initial_balance
        self.account_holder = account_holder
        self.transaction_history = []
    def deposit(self, amount):
        if amount > 0:
            self.initial_balance += amount
            transaction = Transaction("deposit", amount)
            self.transaction_history.append(transaction)
    def withdraw(self, amount):
        if 0 < amount <= self.initial_balance:
            self.initial_balance -= amount
        elif self.initial_balance < amount:
            print("Ошибка: недостаточно средств для снятия.")
    def get_balance(self):
        return self.initial_balance
    def get_transaction_history(self):
        return self.transaction_history
    def get_info(self):
        print(f"Счет: {self.account_number}, Владелец: {self.account_holder}, Баланс: {self.initial_balance}")
