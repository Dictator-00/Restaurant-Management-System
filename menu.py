import csv
from file_handle import file_checker
class Food:
    def __init__(self, name:str, price:float, qty:int=1):
        self.name=name
        self.price=price
        self.qty=qty
    

    def get_name(self):
        return self.name
    

    def get_price(self):
        return self.price
    
    def get_qty(self):
        return self.qty



class Menu:
    def __init__(self):
        file_checker("menu.csv", ["Name", "Price"])
        self.menu_list={}
        with open("menu.csv", "r") as file:
            reader=csv.DictReader(file)
            for row in reader:
                self.menu_list[row["Name"]]=Food(row["Name"], float(row["Price"]))
    
    def add_item(self, name:str, price:float):
        file_checker("menu.csv", ["Name", "Price"])
        if name not in self.menu_list:
            self.menu_list[name]=Food(name, price)
            with open("menu.csv", "a", newline="") as file:
                writer=csv.DictWriter(file, fieldnames=["Name", "Price"])
                writer.writerow({"Name":name, "Price": price})

        else:
            self.menu_list[name]=Food(name, price)
            with open("menu.csv", "r") as file, open("temp.csv", "w", newline="") as temp:
                reader=csv.DictReader(file)
                writer=csv.DictWriter(temp, fieldnames=reader.fieldnames)
                writer.writeheader()
                for row in reader:
                    if row["Name"]==name:
                        row["Price"]=price
                        writer.writerow(row)
                    else:
                        writer.writerow(row)
            import os
            os.replace("temp.csv", "menu.csv")

    def remove_item(self, name:str):
        file_checker("menu.csv", ["Name", "Price"])
        if name in self.menu_list:
            self.menu_list.pop(name)
            with open("menu.csv", "r") as file, open("temp.csv", "w", newline="") as temp:
                reader=csv.DictReader(file)
                writer=csv.DictWriter(temp, fieldnames=reader.fieldnames)
                writer.writeheader()
                for row in reader:
                    if row["Name"]!=name:
                        writer.writerow(row)
            import os
            os.replace("temp.csv", "menu.csv")
        
        else:
            return False # DO somehting here if you want
    
    def get_menu(self):
        file_checker("menu.csv", ["Name", "Price"])
        return self.menu_list
    
    def __str__(self):
        return f'{self.menu_list}'



class Cart(Menu):
    def __init__(self, customer_name):
        Menu.__init__(self)
        self.customer_name=customer_name
        self.cart_items={}
    
    def add_item(self, name, qty=1):
        if name in self.menu_list:
            if name in self.cart_items:
                self.cart_items[name]=Food(name, float(self.menu_list[name].get_price()), int(qty)+int(self.cart_items[name].get_qty()))
            else:
                self.cart_items[name]=Food(name, float(self.menu_list[name].get_price()), int(qty))
        else:
            pass

    def remove_item(self, name, qty=1):
        if qty==self.cart_items[name].get_qty():
            self.cart_items.pop(name)
        
        elif qty>self.cart_items[name].get_qty():
            self.cart_items.pop(name)

        else:
            self.cart_items[name]=Food(name, float(self.cart_items[name].get_price()), int(self.cart_items[name].get_qty())-qty)

    def clear_cart(self):
        self.cart_items={}

    # def 

    def calculate_total_cost(self):
        cost=0
        for i in self.cart_items:
            cost+=float(self.cart_items[i].get_price())*float(self.cart_items[i].get_qty())
        return cost
    
    def get_cust_name(self):
        return self.customer_name
    
    def get_cart(self):
        return self.cart_items
    
    def check_item_in_menu(self, item_name):
        if item_name in self.menu_list:
            return True
        else:
            return False
        
    def check_item_in_cart(self, item_name):
        if item_name in self.cart_items:
            return True
        else:
            False
        

class Order:
    def __init__(self, cart:object):
        file_checker("order.csv", ["OrderID", "CustomerName", "ItemsOrdered", "TotalCost", "Status"])
        __l=[]
        with open("order.csv", "r") as file:
            reader=csv.DictReader(file)
            for row in reader:
                __l.append(int(row["OrderID"]))
        if __l==[]:
            self.orderid=1
        else:
            __m=list(range(min(__l), max(__l)+2))
            __n=[a for a in __m if a not in __l]
            self.orderid=min(__n)
            del __m, __n
        del __l
        self.cart=cart
        self.items_ordered=""
        c=self.cart.get_cart()
        for i in self.cart.get_cart():
            self.items_ordered= i+"x" + str(c[i].get_qty())+", "+self.items_ordered
        self.items_ordered=self.items_ordered[:-2]
    def place_order(self):
        file_checker("order.csv", ["OrderID", "CustomerName", "ItemsOrdered", "TotalCost", "Status"])
        with open("order.csv", "a", newline="") as file:
            writer=csv.DictWriter(file, fieldnames=["OrderID", "CustomerName", "ItemsOrdered", "TotalCost", "Status"])
            writer.writerow({"OrderID": self.orderid, "CustomerName": self.cart.get_cust_name(), "ItemsOrdered":self.items_ordered, "TotalCost": self.cart.calculate_total_cost(), "Status":"Pending" })

    @staticmethod
    def remove_order(order_id):
        file_checker("order.csv", ["OrderID", "CustomerName", "ItemsOrdered", "TotalCost", "Status"])
        with open("order.csv", "r") as file, open("temp.csv", "w", newline="") as temp:
            reader=csv.DictReader(file)
            writer=csv.DictWriter(temp, fieldnames=reader.fieldnames)
            writer.writeheader()
            for row in reader:
                if int(row["OrderID"])!=order_id:
                    writer.writerow(row)
        import os
        os.replace("temp.csv", "order.csv")
        
    @staticmethod
    def complete_order(order_id):
        file_checker("order.csv", ["OrderID", "CustomerName", "ItemsOrdered", "TotalCost", "Status"])
        with open("order.csv", "r") as file, open("temp.csv", "w", newline="") as temp:
            reader=csv.DictReader(file)
            writer=csv.DictWriter(temp, fieldnames=reader.fieldnames)
            writer.writeheader()
            for row in reader:
                if int(row["OrderID"])==order_id:
                    row["Status"]="Completed"
                    writer.writerow(row)
                else:
                    writer.writerow(row)
        import os
        os.replace("temp.csv", "order.csv")


    @staticmethod
    def get_orders():
        order_list={}
        file_checker("order.csv", ["OrderID", "CustomerName", "ItemsOrdered", "TotalCost", "Status"])
        with open("order.csv", "r") as file:
            reader=csv.DictReader(file)
            for row in reader:
                order_list[row["OrderID"]]={"OrderID":row["OrderID"], "CustomerName":row["CustomerName"], "ItemsOrdered":row["ItemsOrdered"], "TotalCost":row["TotalCost"], "Status":row["Status"]}
        return order_list

  

if __name__=="__main__":
    pass
    # rudra_cart=Cart("Rudra")
    # rudra_cart.add_item("Burger",3)
    # rudra_cart.add_item("Maaza")
    # rudra_cart.add_item("Pizza", 5)
    # cart=rudra_cart.get_cart()
    # for i in cart:
    #     print(f'{cart[i].get_name()}, {cart[i].get_price()}, {cart[i].get_qty()}')
    # print(rudra_cart.calculate_total_cost())
    # rudra_order=Order(rudra_cart)
    # # rudra_order.place_order()
    # # rohit_cart=Cart("Rohit")
    # # rohit_cart.add_item("Rasgulla", 15)
    # # rohit_cart.add_item("Maggi")
    # # rohit_order=Order(rohit_cart)
    # # rohit_order.place_order()
    # # rudra_order.place_order()
    # # Order.complete_order(1)
    # Order.remove_order(1)