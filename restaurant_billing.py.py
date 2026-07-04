#Defin the menue of restaurant
menu ={
    "pizza":1200,
    "burger":250,
    "fries":200,
    "cold drink":150,
    "coffe":120,
}

#Greet
print("Welcome to Pizza point")
print("pizza: Rs1200\nburger: Rs250\nfries: Rs200\ncold drink: Rs150\ncoffe: Rs120")
order_total = 0
#80+45 = 125
item_1 = input("Enter the name of item you want to order =")
if item_1 in menu:
    order_total += menu [item_1]#0 +50
    print(f"your item{item_1}has been added to your order")
else:
    print(f"ordered item {item_1}is not available yet!")

another_order = input("Do you want to add another item? (Yes/No) ")
if another_order == "Yes": 
    item_2 = input("Enter the name of second item =")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item{item_2} has been added to order")
    else:
        print(f"ordered item{item_2} is not available!")

    print(f"The total amount of items to pay is {order_total}")
