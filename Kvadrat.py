# from asd import Die
# from gg import DiceGame
# while True:
#     vibor = int(input("1.выберете колличество костей\n2.бросить все кости\n3.вывести информацию о костях\n4.вывести общую сумму цифр на костях"))
#     if vibor == 1:
#         number_of_dice = int(input())
#         dicegame = DiceGame(number_of_dice,[])
#     elif vibor == 2:
#         dicegame.roll_dice()
#     elif vibor == 3:
#         dicegame.get_dice_values()
#     elif vibor == 4:
#         dicegame.calculate_total()
from random import randint
from asd import BankAccount
while True:
    vibor = int(input("1.Создать ползователя\n2.Внести сумму на счет\n3.Снять сумму с счета\n4.Вывести текущий баланс\n5.Вывести историю транзакций\n6.Вывести всю информацию\n7.Выход"))
    if vibor == 1:
        name = input("ВВедите имя")
        numder = randint(100000,999999)
        balanc = 0
        bankAccount = BankAccount(numder,name,balanc)
    elif vibor == 2:
        amount = float(input("Введите сумму"))
        bankAccount.deposit(amount)
    elif vibor == 3:
        amount = float(input("Введите сумму"))
        bankAccount.withdraw(amount)
    elif vibor == 4:
        bankAccount.get_balance()
    elif vibor == 5:
        bankAccount.get_transaction_history()
    elif vibor == 6:
        bankAccount.get_info()
    elif vibor == 7:
        break