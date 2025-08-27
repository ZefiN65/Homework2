# import datetime
# from random import randint
# from gg import Json
# from asd import Pet
# json = Json()
# TralalailoTralala = json.des()
# if TralalailoTralala["Alive"] == True:
#     Today = datetime.date.today().day - TralalailoTralala["Date"].day
#     name = TralalailoTralala["Name"]
#     hunger = TralalailoTralala["Hunger"] + Today * 10
#     happiness = TralalailoTralala["Happiness"] - Today * 10
#     energy = TralalailoTralala["Energy"]  - Today * 10
#     is_alive = True
#     pet = Pet(name,hunger,happiness,energy,is_alive)
#     pet.proverka()
# if TralalailoTralala["Alive"] == False or pet.is_alive == False:
#     name = input("Введите имя питомца:")
#     hunger = randint(0, 50)
#     happiness = randint(50, 100)
#     energy = randint(50, 100)
#     is_alive = True
#     pet = Pet(name,hunger,happiness,energy,is_alive)
# while is_alive == True:
#     print("1.Покормить\n2.Поиграть\n3.Поспать\n4.Вывести информацию\n5.Выйти")
#     vibor = int(input())
#     if vibor == 1 and pet.is_alive == True:
#         chislo = int(input())
#         pet.feed(chislo)
#     elif vibor == 2 and pet.is_alive == True:
#         chislo = int(input())
#         pet.play(chislo)
#     elif vibor == 3 and pet.is_alive == True:
#         chislo = int(input())
#         pet.sleep(chislo)
#     elif vibor == 4:
#         pet.check_status()
#     elif vibor == 5:
#         json.ser(pet)
#         break
#     if  pet.is_alive == False:
#         print(f"Ваш питомец {pet.name} умер.")
#         json.ser(pet)
#         break
# from asd import Metric
# from gg import Server
# nameser = input("Введите название сервера:")
# slovir = {}
# server = Server(nameser, slovir)
# while True:
#     print("1.Добавить метрику\n2.Найти метрику\n3.Проверить метрики\n4.Выход")
#     vibor = int(input())
#     if vibor == 1:
#         name = input("Введите название метрики")
#         value = int(input("Введите значение метрики"))
#         metric = Metric(name,value)
#         server.add_metric(metric)
#     if vibor == 2:
#         metric_name = input("Введите название метрики для поиска")
#         metric = server.get_metric(metric_name)
#         metric.get_info()
#     if vibor == 3:
#         threshold = int(input("Введите значение для проверки метрик"))
#         server.check_critical_metrics(threshold)
#     if vibor == 4:
#         break
# from asd import LaBUBU
# from gg import Container
# nameC = input("Введите название контейнера: ")
# labubus = {
#
# }
# container = Container(nameC,labubus)
# while True:
#     vibor = int(input("1.Создать Лабубу\n2.Вывести информацию о даной фигурке\n3.Добавить фигурку Лабубу в контейнер\n4.Удалить фигурку Лабубу по имени\n5.Вывести информацию о содержимом контейнера\n6.Найти фигурку Лабубу по имени\n7.Выход\n"))
#     if vibor == 1:
#         seriesL = input("Введите серию Лабубу: ")
#         nameL = input("Введите имя Лабубу: ")
#         editionL = input("Введите дополнительную информацию о лабубу(не обязательно): ")
#         labubu = LaBUBU(seriesL, nameL, editionL)
#     elif vibor == 2:
#         labubu.display_labubu()
#     elif vibor == 3:
#         container.add_labubu(labubu)
#     elif vibor == 4:
#         labubu_name = input("Введите имя фигурки")
#         container.remove_labubu(labubu_name)
#     elif vibor == 5:
#         print(container.display_container())
#     elif vibor == 6:
#         labubu_name = input("Введите имя фигурки: ")
#         print(container.get_labubu(labubu_name))
#     elif vibor == 7:
#         break
# from asd import Resource
# from gg import Factory
# name = input("Введите название материала: ")
# amount = float(input("Введите колличество маьериала: "))
# resource = Resource(name,amount)
# namef = input("Введите название фабрики")
# input_resources = {
#     resource : int(input("Введите необходимое колличество для производства"))
# }
# name2 = input("Введите название ресурса: ")
# amount2 = 0
# output_resource = Resource(name2,amount2)
# production_rate = int(input("Введите колличество для производства"))
# factory = Factory(namef, input_resources,output_resource,production_rate)
# while True:
#     vibor = int(input(f"1.Добавить материал\n2.Создать ресурс\n3.Вывести информацию о материалах\n4.Вывести информацию о ресурсе\n5.Выход\n"))
#     if vibor == 1:
#         amount = int(input("Введите колличество для добавления"))
#         resource.add_amount(amount)
#     elif vibor == 2:
#         factory.produce()
#     elif vibor == 3:
#         resource.get_info()
#     elif vibor == 4:
#         factory.get_info()
#     elif vibor == 5:
#         break
from asd import Die
from gg import DiceGame
while True:
    vibor = int(input("1.выберете колличество костей\n2.бросить все кости\n3.вывести информацию о костях\n4.вывести общую сумму цифр на костях"))
    if vibor == 1:
        number_of_dice = int(input())
        dicegame = DiceGame(number_of_dice,[])
    elif vibor == 2:
        dicegame.roll_dice()
    elif vibor == 3:
        dicegame.get_dice_values()
    elif vibor == 4:
        dicegame.calculate_total()
