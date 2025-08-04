from menu import Menu,MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
go=True
men=Menu()
cof=CoffeeMaker()
mon=MoneyMachine()
while go:
    order_name=input(f"What would you like? ({men.get_items()}) : ")
    if order_name=="off":
        go=False
    elif order_name=="report":
        cof.report()
        mon.report()
    else:
        menuit = men.find_drink(order_name)
        if menuit!=None:
            if cof.is_resource_sufficient(menuit):
                    if mon.make_payment(menuit.cost):
                        cof.make_coffee(menuit)
        else:
            print("Please give a correct input")