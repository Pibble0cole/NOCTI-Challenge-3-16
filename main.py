"""
this program reads the snack bar menu items and allows users to enter an order and print it
"""

#holds the order
order_list = []
#holds the menu items
menu_list = []
container = []
ordernum = 0

with open("menu.txt", "r") as file:
    menu_list2 = file.readlines()

for line in menu_list2:
    line = line.strip()
    line = line.split(',')
    menu_list.append(line)

for i in range(1, len(menu_list)):
    menu_list[i][1] = float(menu_list[i][1])

while True:
    new_order = input("would you like to create a new order?(y/n): ")
    if new_order == "n":
        break
    ordernum += 1
    
    while True:
        print("please select an item or type 'end'")
        for line in menu_list:
            for item in line:
                print(item, end= "")
            print()
        print()
        order = input("Item: ")
        for item in menu_list:
            if item[0] == order:
                container.append(order)
                total = total + item[1]
                print(total)
        if order == 'end':
            break
with open("orders.txt", "a") as order_file:
    order_file.write(str(ordernum) + str(container)+ str(total)+"\n")