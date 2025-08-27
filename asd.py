# class Pet:
#     def __init__(self,name,hunger,happiness,energy,is_alive):
#         self.name = name
#         self.hunger = hunger
#         self.happiness = happiness
#         self.energy = energy
#         self.is_alive = is_alive
#     def feed(self,amount):
#         if amount >= self.hunger:
#             self.hunger = 0
#         elif amount <= self.hunger:
#             self.hunger -= amount
#         if self.energy + amount // 2 > 100:
#             self.energy = 100
#         elif self.energy + amount // 2 < 100:
#             self.energy += amount // 2
#         self.proverka()
#         print(f"Голод питомца уменьшился на: {amount}\nГолод питомца равен: {self.hunger}\nЭнергия питомца увеличилась на: {amount / 2}\nЭнергия питомца равна: {self.energy}")
#     def play(self,duration):
#         if self.happiness + duration > 100:
#             self.happiness = 100
#         elif self.happiness + duration < 100:
#             self.happiness += duration
#         if self.energy - duration < 0:
#             self.energy = 0
#         elif self.energy - duration < 0:
#             self.energy -= duration
#         if self.hunger + duration // 3 > 100:
#             self.hunger = 100
#         elif self.hunger + duration // 3 < 100:
#             self.hunger += duration // 3
#         self.proverka()
#         print(f"Счастье питомца увеличилось на: {duration}\nСчастье питомца равно: {self.happiness}\nЭнергия питомца уменьшилась на: {duration}\nЭнергия питомца равна: {self.energy}\nГолод питомца увеличился на: {duration / 3}\nГолод питомца равен: {self.hunger}")
#     def sleep(self,duration):
#         if self.energy + duration > 100:
#             self.energy = 100
#         elif self.energy + duration < 100:
#             self.energy += duration
#         if self.hunger + duration // 4 > 100:
#             self.hunger = 100
#         elif self.hunger + duration // 4 < 100:
#             self.hunger += duration // 4
#         if self.happiness - duration // 5 < 0:
#             self.happiness = 0
#         elif self.happiness - duration // 5 > 0:
#             self.happiness -= duration // 5
#         self.proverka()
#         print(f"Энергия питомца увеличилась на: {duration}\nЭнергия питомца равна: {self.energy}\nГолод питомца увеличился на: {duration / 4}\nГолод питомца равен: {self.hunger}\nСчастье питомца уменьшилось на: {duration / 5}\nСчастье питомца равно: {self.happiness}")
#     def check_status(self):
#         print(f"Имя: {self.name}\nЭнергия равна: {self.energy}\nГолод равен: {self.hunger}\nСчастье равно: {self.happiness}")
#         self.proverka()
#     def proverka(self):
#         if self.energy <= 0 or self.hunger >= 100 or self.happiness <= 0:
#             self.is_alive = False
# class Metric:
#     def __init__(self, name, value):
#         self.name = name
#         self.value = value
#     def get_info(self):
#         print(f"Метрика{self.name}\nЗначение{self.value}")
#     def is_critical(self, threshold):
#         if threshold > self.value:
#             return True
#         elif threshold < self.value:
#             return False
# class LaBUBU:
#     def __init__(self,series,name,edition):
#         self.series = series
#         self.name = name
#         self.edition = edition
#     def display_labubu(self):
#         print(f"Серия: {self.series}, Имя: {self.name}, Издание: {self.edition}")
# class Resource:
#     def __init__(self,name,amount):
#         self.name = name
#         self.amount = amount
#     def add_amount(self, quantity):
#         self.amount += quantity
#     def remove_amount(self, quantity):
#         self.amount -= quantity
#         if quantity > self.amount:
#             self.amount = 0
#     def get_info(self):
#         print(f"Ресурс : {self.name}\nКолличество : {self.amount}")
# class Product:
#     def __init__(self,name,price,quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
#     def display_product(self):
#         print(f"Название: {self.name} Цена: {self.price} Количество: {self.quantity}")
#     def update_price(self,new_price):
#         self.price = new_price
#     def update_quantity(self,new_quantity):
#         self.quantity = new_quantity
# class Task:
#     def __init__(self,description,priority):
#         self.description = description
#         self.priority = priority
#         self.is_completed = False
#     def __str__(self):
#         return f"{self.description} Приоритет: {self.priority}, Завершена: {self.is_completed}"
#     def mark_completed(self):
#         self.is_completed = True
from random import randint
class Die:
    def __init__(self,sides):
        self.sides = sides
    def roll(self):
        current_value = randint(1,self.sides)
        return current_value
