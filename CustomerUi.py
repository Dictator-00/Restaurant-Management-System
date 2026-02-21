from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter.ttk import Combobox

import menu as m



menu=m.Menu().get_menu()
food_menu={}
for i in menu:
    food_menu[i]=menu[i].get_price()

class CustomerUi:
    def __init__(self,win, customer_name):
        self.win = win
        self.win.config(bg="khaki")
        self.win.title("Menu & Cart")
        self.win.geometry(f"{self.win.winfo_screenwidth()}x{self.win.winfo_screenheight()}")
        self.win.state("zoomed")
        self.win.resizable(0,0)
        self.customer_cart=m.Cart(customer_name)
        self.menu_list_box()
        self.add_to_cart()




    def menu_list_box(self):
        top_frame=Frame(self.win)
        top_frame.pack(anchor="n")
        self.label=Label(top_frame,text=f"{20 * " "}MENU {47 * " "}CART {20 * " "}",font=("Courier",20,"bold"),bg="grey")
        self.label.pack()

        self.menu_list_box1=Listbox(top_frame,height=20,width=85,font="Helvetica 12")
        self.menu_list_box1.pack(side="left")
        for j in food_menu:
            self.menu_list_box1.insert(END, f"Name-{j} , Price-{food_menu[j]}")


        self.cart_list_box1 = Listbox(top_frame, height=20, width=85, font="Helvetica 12")
        self.cart_list_box1.pack(side="right")
    def add_to_cart(self):
        label1=Label(self.win,text="Add Items:",font=("Courier",25,"bold"),fg="SkyBlue3",bg="khaki",highlightthickness=0)
        label1.pack()
        label2=Label(self.win,text="Enter Item Name : ",font=("Courier",12,"bold"),bg="khaki",highlightthickness=0)
        label2.place(x=760,y=478)
        self.entry1=ttk.Combobox(self.win,width=30,values=[x for x in food_menu], state="readonly")
        self.entry1.place(x=940,y=480)

        # self.add_name=entry1.get()
        label3=Label(self.win,text="Enter Quantity  : ",font=("Courier",12,"bold"),bg="khaki",highlightthickness=0)
        label3.place(x=760,y=508)
        self.quantity_box=Spinbox(self.win,from_=1,to=10,width=5, wrap=True)
        self.quantity_box.place(x=940,y=510)
        #self.add_quantity=quantity_box.get()
        add_button=Button(self.win,text="Add To Cart",font=("Courier",12,"bold"),borderwidth=5,bg="gold2",command=self.view_in_cart)
        add_button.place(x=890,y=550)
        label4=Label(self.win,text="Remove Items:",font=("Courier",25,"bold"),fg="SkyBlue3",bg="khaki",highlightthickness=0)
        label4.place(x=840,y=600)

        label5=Label(self.win,text="Enter Item Name : ",font=("Courier",12,"bold"),bg="khaki",highlightthickness=0)
        label5.place(x=760,y=648)
        self.remove_item_name_entry=ttk.Combobox(self.win,width=30, state="readonly")
        self.remove_item_name_entry.place(x=940,y=650)

        label6=Label(self.win,text="Enter Quantity  : ",font=("Courier",12,"bold"),bg="khaki",highlightthickness=0)
        label6.place(x=760,y=680)
        self.remove_quantity_box=ttk.Spinbox(self.win, from_=1,to=1,width=5,wrap=True, state="disabled")
        self.remove_quantity_box.place(x=940,y=680)


        self.remove_button=Button(self.win,text="Remove Item",font=("Courier",12,"bold"),borderwidth=5,bg="gold2",command=self.remove_from_cart, state="disabled")
        self.remove_button.place(x=890,y=720)

        self.label7=Label(self.win,text="Total Amount :- $0",font=("Courier",20,"bold"),bg="khaki",highlightthickness=0,fg="indian red")
        self.label7.place(x=795,y=780)

        self.clear_cart1=Button(self.win,text="Clear Cart",font=("Courier",12,"bold"),borderwidth=5,bg="tomato",command=self.clear_full_cart)
        self.clear_cart1.place(x=775,y=830)

        self.place_order=Button(self.win,text="Place Order",font=("Courier",12,"bold"),borderwidth=5,bg="tomato",command=self.place_order_1)
        self.place_order.place(x=1025,y=830)
        self.remove_item_name_entry.bind("<<ComboboxSelected>>", self.remove_button_disable)
    def view_in_cart(self):
        item_name=self.entry1.get()
        item_qty=self.quantity_box.get()
        self.customer_cart.add_item(item_name,item_qty)
        cart=self.customer_cart.get_cart()
        self.cart_list_box1.delete(0, END)
        for item in cart:
            self.cart_list_box1.insert(END, f"Item Name: {item}, Price: {cart[item].get_price()}, Qty: {cart[item].get_qty()}")

        self.label7.config(text=f"Total Amount :- ${self.customer_cart.calculate_total_cost()}")
        self.remove_item_name_entry["values"] = [x for x in self.customer_cart.get_cart()]


    def remove_button_disable(self, event):
        cart=self.customer_cart.get_cart()
        if self.remove_item_name_entry.get()=="":
            self.remove_button.config(state="disabled")
            self.remove_quantity_box.config(state="disabled")
        else:
            self.remove_button.config(state="normal")
            self.remove_quantity_box.config(state="normal")
            self.remove_quantity_box.set(1)
            self.remove_quantity_box.config(to=int(cart[self.remove_item_name_entry.get()].get_qty()))

    def remove_from_cart(self):
        try:
            item_remove=self.remove_item_name_entry.get()
            quantity_remove=int(self.remove_quantity_box.get())
            self.customer_cart.remove_item(item_remove,quantity_remove)
            cart = self.customer_cart.get_cart()
            self.cart_list_box1.delete(0, END)
            for item in cart:
                self.cart_list_box1.insert(END, f"Item Name: {item}, Price: {cart[item].get_price()}, Qty: {cart[item].get_qty()}")
                self.remove_quantity_box.set(1)
                self.remove_quantity_box.config(to=int(cart[self.remove_item_name_entry.get()].get_qty()))
            self.label7.config(text=f"Total Amount :- ${self.customer_cart.calculate_total_cost()}")
            self.remove_item_name_entry["values"] = [x for x in cart]
            if self.remove_item_name_entry.get() not in cart:
                self.remove_item_name_entry.set("")
                self.remove_button.config(state="disabled")
                self.remove_quantity_box.set(1)
                self.remove_quantity_box.config(state="disabled")
        except KeyError :
            messagebox.showinfo("No Item","Item is not in cart .")
    def clear_full_cart(self):
        self.customer_cart.clear_cart()
        self.cart_list_box1.delete(0, END)
        self.label7["text"]="Total Amount :- $ 0.00"
        self.remove_item_name_entry.set("")
        self.remove_button.config(state="disabled")
        self.remove_item_name_entry["values"] = [x for x in self.customer_cart.get_cart()]
        self.remove_quantity_box.set(1)
        self.remove_quantity_box.config(state="disabled")

    def place_order_1(self):
        if self.customer_cart.calculate_total_cost()!=0:
            self.win1=Toplevel(self.win)
            self.win1.config(bg="white smoke")
            self.win1.resizable(0,0)
            self.win1.grab_set()
            self.win1.title("BILL")
            self.win1.minsize(height=500,width=402)
            label8=Label(self.win1,text="BILL",font=("Helvetica",20,"bold"),fg="red",bg="white smoke",highlightthickness=0)
            label8.pack()
            label9=Label(self.win1,text=f"{" "*15}Item Name {" "*20} Price {" "*10}Quantity {" " * 4} Total Price",font=("Helvetica",13,"bold"))
            label9.pack()
            #frames:
            main_frame_top=Frame(self.win1,height=300,width=550,highlightthickness=0, bg="white smoke")
            #food_item_label=Label(self.win,text="Item Name",font=("Helvetica",13,"bold"))
            #food_item_label.pack()
            frame1 = Frame(main_frame_top, bd=2, relief="solid",height=310,width=250, bg="white smoke")
            frame1.pack(side="left", expand=True, fill=BOTH, pady=5)


            frame2 = Frame(main_frame_top, bd=2, relief="solid",height=310,width=100, bg="white smoke")
            frame2.pack(side="left", expand=True, fill=BOTH, pady=5)


            frame3 = Frame(main_frame_top, bd=2, relief="solid",height=310,width=100, bg="white smoke")
            frame3.pack(side="left", expand=True, fill=BOTH, pady=5)


            frame4=Frame(main_frame_top,bd=2,relief="solid",height=310,width=100, bg="white smoke")
            frame4.pack(side="left", expand=True, fill=BOTH, pady=5)

            main_frame_top.pack()

            cart = self.customer_cart.get_cart()

            for items in cart:
                item_label=Label(frame1,text=f"{items}",font=("Aireal",10,"bold"),height=1,width=34)
                item_label.pack()
                price_label=Label(frame2,text=f"{cart[items].get_price()}",font=("Aireal",10,"bold"),height=1,width=10)
                price_label.pack()
                qty_label=Label(frame3,text=f"{cart[items].get_qty()}",font=("Aireal",10,"bold"),height=1,width=10)
                qty_label.pack()
                totalprice_label=Label(frame4,text=f"{cart[items].get_price() * cart[items].get_qty()}",font=("Aireal",10,"bold"),height=1,width=10)
                totalprice_label.pack()
            label10=Label(self.win1,text=f"Total Amount :- ${self.customer_cart.calculate_total_cost()}",font=("Courier",20,"bold"),bg="white smoke",highlightthickness=0)
            label10.pack(pady=15)

            confirm_button=Button(self.win1,text="Confirm",font=("Courier",12,"bold"),borderwidth=5,bg="plum1",command=self.confirm_message)
            confirm_button.pack()





        else:
            messagebox.showinfo("Empty Cart", 'Your Cart Is Empty !')
    def confirm_message(self):
        o1=m.Order(self.customer_cart)
        o1.place_order()
        self.win.destroy()
        messagebox.showinfo("Order Confirmed","Your Order Is Successfully Placed..!")







if __name__=="__main__":
    win=Tk()
    a=CustomerUi(win,"amith")
    win.mainloop()