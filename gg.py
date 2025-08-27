#
# import datetime
# import orjson
# class Json:
#      def ser(self,pet):
#          slovir = {
#              "Date" : datetime.date.today(),
#              "Name" : pet.name,
#              "Hunger" : pet.hunger,
#              "Happiness" : pet.happiness,
#              "Energy" : pet.energy,
#              "Alive" : pet.is_alive
#          }
#          with open("slovir.json", "w",encoding="utf-8") as file:
#              json = orjson.dumps(slovir)
#              json_str = json.decode("utf-8")
#              file.write(json_str)
#      def des(self):
#          with open("slovir.json", "r",encoding="utf-8") as file:
#              BallerinaCappuccina = orjson.loads(file.read())
#              BallerinaCappuccina["Date"] = datetime.date.fromisoformat(BallerinaCappuccina["Date"])
#              return BallerinaCappuccina
# class Server:
#     def __init__(self, name, metrics):
#         self.name = name
#         self.metrics = metrics
#     def add_metric(self, metric):
#         self.metrics[metric.name] = metric
#     def get_metric(self, metric_name):
#         if metric_name in self.metrics:
#             return self.metrics[metric_name]
#         elif metric_name not in self.metrics:
#             return
#     def check_critical_metrics(self, threshold):
#         for key,value in self.metrics.items():
#             if value.is_critical(threshold) == False:
#                 value.get_info()
# class Container:
#     def __init__(self,name,labubus):
#         self.name = name
#         self.labubus = labubus
#     def add_labubu(self,labubu):
#         self.labubus = {
#             labubu.name : labubu
#         }
#     def remove_labubu(self,labubu_name):
#         if labubu_name in self.labubus:
#             del self.labubus[labubu_name]
#         elif labubu_name not in self.labubus:
#              return "Нет Лабубу с таким именем"
#     def display_container(self):
#         return self.labubus
#     def get_labubu(self ,labubu_name):
#
#         elif labubu_name not in self.labubus:
#             return "Нет Лабубу с таким именем"
# class Factory:
#     def __init__(self, name, input_resources,output_resource,production_rate):
#         self.name = name
#         self.input_resources = input_resources
#         self.output_resource = output_resource
#         self.production_rate = production_rate
#     def can_produce(self):
#         for key, value in self.input_resources.items():
#             if key.amount >= value:
#                 return True
#             else :
#                 return False
#     def produce(self):
#         if self.can_produce() == True:
#             for key, value in self.input_resources.items():
#                 key.amount -= value
#                 self.output_resource.amount += self.production_rate
#         elif self.can_produce() == False:
#             print("Недостаточно ресурсов!")
#             return False
#     def get_info(self):
#         print(f"{self.output_resource.name} : {self.output_resource.amount}")
# class Warehouse:
#     def __init__(self):
#         self.products = {}
#     def add_product(self,product):
#         if product.name not in self.products:
#             self.products[product.name] = product
#         else:
#             print("Уже есть такой продукт")
#     def remove_product(self,product_name):
#         if product_name in self.products:
#             del self.products[product_name]
#         else:
#             print("Такого продукта нет")
#     def get_product(self,product_name):
#         if product_name in self.products:
#             return self.products[product_name]
#         else:
#             return
#     def display_all_products(self):
#         for key,value in self.products.items():
#             value.display_product()
#     def total_value(self):
#         res = 0
#         for key,value in self.products.items():
#             res += value.price * value.quantity
#         print(res)
# class TaskManager:
#     def __init__(self,tasks):
#         self.tasks = tasks
#     def add_task(self, task):
#         self.tasks.append(task)
#     def remove_task(self, description):
#         for i in self.tasks:
#             if i[] == description:
from asd import Die
class DiceGame:
    def __init__(self,number_of_dice,dice):
        self.number_of_dice = number_of_dice
        self.dice = dice
        for i in range(self.number_of_dice):
            num = int(input("Введите максимальное значение кости"))
            die = Die(num)
            res = die.roll()
            self.dice.append(res)
    def roll_dice(self):
        number = int(input("введите максимальное значение кости"))
        die = Die(number)
        num = -1
        for i in self.dice():
            num += 1
            res = die.roll()
            self.dice[num] = res
    def get_dice_values(self):
        print(self.dice)
    def calculate_total(self):
        suma = 0
        for i in self.dice():
            suma += i
        print(suma)