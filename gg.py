# from asd import Die
# class DiceGame:
#     def __init__(self,number_of_dice,dice):
#         self.number_of_dice = number_of_dice
#         self.dice = dice
#         for i in range(self.number_of_dice):
#             num = int(input("Введите максимальное значение кости"))
#             die = Die(num)
#             res = die.roll()
#             self.dice.append(res)
#     def roll_dice(self):
#         number = int(input("введите максимальное значение кости"))
#         die = Die(number)
#         num = -1
#         for i in self.dice():
#             num += 1
#             res = die.roll()
#             self.dice[num] = res
#     def get_dice_values(self):
#         print(self.dice)
#     def calculate_total(self):
#         suma = 0
#         for i in self.dice():
#             suma += i
#         print(suma)
from datetime import datetime
class Transaction:
    def __init__(self, type, amount):
        self.type = type
        self.amount = amount
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    def get_info(self):
        print(f"{self.timestamp}:{self.type}-{self.amount}")