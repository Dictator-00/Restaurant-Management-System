from tkinter import *
from menu import *
from tkinter import ttk
import CustomerUi
from tkinter import messagebox

class RestaurantUI:
    def __init__(self, win):
        self.win = win
        win.title("Login")
        win.geometry("700x500")
        win.state("zoomed")
        win.config(bg='light blue')
        self.menu = Menu()

        self.frame00 = Frame(win, bg='light blue') #frame00 - welcome heading @home_pg
        self.frame00.pack()
        label0 = Label(self.frame00, text = "Welcome to RMS!", font=("Helvetica, 48"), bg='light blue').pack() # label0 - welcome to rms @home_pg

        self.frame0 = Frame(win, bg='light blue') # frame0 - login option @home_pg
        self.frame0.place(relx=0.5, rely=0.5, anchor=CENTER)

        btn0 = Button(self.frame0, text="Place Order", fg='black', bg='orange', font=("Helvetica, 30"), width=13, borderwidth=4, command=self.cust_login).pack()
        # btn0 - place order button @home_pg
        lab10 = Label(self.frame0, text=' ', bg='light blue', font=('Arial, 20')).pack() # lab10 - space label @home_pg
        btn00 = Button(self.frame0, text="Login for admin", font=("Helvetica, 30"), width=13, borderwidth=4, bg='yellow', command=self.adminside).pack()
        #btn00 - login for admin @home_pg


    def cust_login(self):
        self.cust_login_win=Toplevel(self.win)
        self.cust_login_win.geometry("400x300")
        self.cust_login_win.resizable(0,0)
        self.cust_login_win.grab_set()
        f1=Frame(self.cust_login_win)
        Label(f1, text="Customer Name:").grid(column=0, row=0)
        self.customer_name_entry=Entry(f1)
        self.customer_name_entry.grid(column=1, row=0)
        Button(f1, text="Login", command=self.custside).grid(column=1, row=1)
        f1.place(anchor="center", relx=0.5, rely=0.5)

    def custside(self): #executes after 'place order'
        # name=self.customer_name_entry.get()
        try:
            name=float(self.customer_name_entry.get())
            messagebox.showerror("Error", "Enter Valid Name!")
        except ValueError:

            name=self.customer_name_entry.get()
            if name=="":
                messagebox.showerror("Error", "Enter Valid Name!")
            else:
                self.cust_login_win.destroy()
                win_cust=Toplevel(self.win)
                cust_win=CustomerUi.CustomerUi(win_cust, name)
        # win_cust.mainloop()



    def adminside(self): #executes after 'login for admin'

        # pg1:-

        self.win.title("Admin login")

        self.frame0.destroy()
        self.frame00.destroy()

        self.label100 = Label(self.win, text='Welcome!', bg='light blue', font=('Arial, 48')) # label100 - welcome @pg1
        self.label100.pack()
        
        self.frame1 = Frame(self.win, bg='light blue') # frame1 - restaurant password @pg1
        self.frame1.place(relx=0.5, rely=0.5, anchor=CENTER)

        label10 = Label(self.frame1, text='Restaurant code:', bg='light blue', font=('Arial, 24')).grid(row=0, column=0) # label10 - restaurant code @pg1
        self.e1 = Entry(self.frame1, width=25, font=('Arial, 24')) # e1 - entry box for resto code @pg1
        self.e1.grid(row=0, column=1)
        self.lab1 = Label(self.frame1, text=' ', bg='light blue', font=('Arial, 24')) # lab1 - space label @pg1
        self.lab1.grid(row=1, column=0, columnspan=2)

        btn1 = Button(self.frame1, text='OK', width=10, font=('Arial, 18'), command=self.rcode).grid(row=2, column=0, columnspan=2)
        # btn1 - check restaurant code @pg1

    def rcode(self): # executes for checking reastaurant code
            code = self.e1.get()
            if code == '2024':
                self.admin_main()
                pass
            else:
                self.lab1.configure(text='Incorrect code!',fg='red', font=('Arial, 24'))


    def admin_main(self): # executes after checking restaurant code

        self.win.title("admin options")
        self.win.configure(bg='lightblue')
           
        self.frame1.destroy()
        self.label100.destroy()
        
        self.frame2 = Frame(self.win, bg='light blue') # frame2 - admin options @pg2
        self.frame2.place(relx=0.5, rely=0.5, anchor=CENTER)
        
        self.label2 = Label(self.win, text='Welcome to admin side', bg='light blue', font=('Arial, 48')) # label2 - welcome to admin side heading
        self.label2.pack()
        
        btn2 = Button(self.frame2, text="Track Orders", fg='black', bg='light green', font=("Arial, 24"), width=20, borderwidth=4, command=self.trackorders).pack()
        # btn2 - Track orders button @pg2
        lab2 = Label(self.frame2, text=' ', bg='light blue', font=('Arial, 24')).pack() # lab2 - space label @pg2
        btn20 = Button(self.frame2, text="Manage Menu", font=("Arial, 24"), width=20, borderwidth=4, bg='light green', command=self.manage_menu).pack()
        # btn2 - Manage menu button @pg2


    def trackorders(self): # executes after clicking 'track orders'
        self.win.title("Track orders")
                
        self.frame2.destroy()
        self.label2.destroy()

        orderdict = Order.get_orders()
        self.orderlist = list(orderdict.values())

        self.frame4 = Frame(self.win, bg='light blue')
        self.frame4.pack()

        label40 = Label(self.frame4, text='Orders remaining', font=('Arial, 50'), bg='light blue')
        label40.pack()

        lab4 = Label(self.frame4, text=' ', font=('Arial, 22'), bg='light blue')
        lab4.pack()

        self.frame40 = Frame(self.win, bg = 'lightblue')
        self.frame40.pack()

        self.pendorders = list(filter(lambda x: x['Status']=='Pending', self.orderlist))

        def sortdict(l):
            l1 = []
            idlist = [x['OrderID'] for x in l]

            for i in l:
                m = min(idlist)
                if i['OrderID']==m:
                    l1.append(i)
                    idlist.remove(m)

            return l1

        pendorders1 = sortdict(self.pendorders)

        listboxid = Listbox(self.frame40, height = 13, width = 6, bg = "lightblue", borderwidth=0, font=('Arial, 24'))
        listboxcust = Listbox(self.frame40, height = 13, width = 10, bg = "lightblue", borderwidth=0, font=('Arial, 24'))
        listboxitems = Listbox(self.frame40, height = 13, width = 40, bg = "lightblue", borderwidth=0, font=('Arial, 24'))
        listboxcost = Listbox(self.frame40, height = 13, width = 7, bg = "lightblue", borderwidth=0, font=('Arial, 24'))
        listboxstatus = Listbox(self.frame40, height = 13, width = 9, bg = "lightblue", borderwidth=0, font=('Arial, 24'))
        
        counter = 1
        for order in pendorders1:
            print(order)
            listboxid.insert(counter, order['OrderID'])
            listboxcust.insert(counter, order['CustomerName'])
            listboxcost.insert(counter, order['TotalCost'])
            listboxstatus.insert(counter, order['Status'])

            itemlist = order['ItemsOrdered'].split(sep=', ')

            it = ''
    
            for item in itemlist:
                itemno = item.split('x')
                it = itemno[0] + ' x ' + itemno[1] + ', ' + it

            it = it[:-2]

            listboxitems.insert(counter, it)

        listboxid.grid(row=1, column=0)
        listboxcust.grid(row=1, column=1)
        listboxitems.grid(row=1, column=2)
        listboxcost.grid(row=1, column=3)
        listboxstatus.grid(row=1, column=4)

        labid = Label(self.frame40, text=' Order ID ', font=('Arial, 18'))
        labcust = Label(self.frame40, text='Customer Name', font=('Arial, 18'))
        labitem = Label(self.frame40, text='Items Ordered', font=('Arial, 18'), width=51)
        labcost = Label(self.frame40, text=' Total Cost ', font=('Arial, 18'))
        labstat = Label(self.frame40, text='Status', font=('Arial, 18'), width=11)

        labid.grid(row=0, column=0)

        labcust.grid(row=0, column=1)
        labitem.grid(row=0, column=2)
        labcost.grid(row=0, column=3)
        labstat.grid(row=0, column=4)

        
        self.frame41 = Frame(self.win, bg='lightblue')
        self.frame41.pack()

        btn41 = Button(self.frame41, text='<--- BACK', command=self.trackord_admain, font=('Arial, 24'), bg='light grey')
        btn41.grid(row=0, column=0)

        lab42 = Label(self.frame41, text='                  ',font=('Arial, 64'), bg='light blue')
        lab42.grid(row=0, column=2)

        btn4 = Button(self.frame41, text='Complete Order', font=('Arial, 24'), bg='yellow', command=self.complete)
        btn4.grid(row=0, column=3)

        lab41 = Label(self.frame41, text='                  ',font=('Arial, 64'), bg='light blue')
        lab41.grid(row=0, column=4)

        btn40 = Button(self.frame41, text='Order History', font=('Arial, 24'), bg='orange', command=self.orderHistory)
        btn40.grid(row=0, column=5)

    def complete(self):
        self.win1 = Tk()
        self.win1.geometry('300x150')
        self.win1.title('Complete Order')

        self.orderids = [x["OrderID"] for x in self.pendorders]
        self.orderids.sort()

        self.combobox4 = ttk.Combobox(self.win1, values=self.orderids, width=30, state="readonly")
        self.combobox4.pack(pady=15)
        self.combobox4.set("select order ID")

        self.lab400 = Label(self.win1, text=' ', font=('Arial, 10'))
        self.lab400.pack()

        btn400 = Button(self.win1, text='Complete Order', borderwidth=2, width=15, command=self.completeOrder)
        btn400.pack(pady=10)

    def completeOrder(self):
        compid = self.combobox4.get()

        if compid in self.orderids:
            self.win1.destroy()
            Order.complete_order(int(compid))
            self.frame4.destroy()
            self.frame40.destroy()
            self.frame41.destroy()
            self.trackorders()

        else:
            self.lab400.configure(text='Enter valid Order ID', fg='red')

    def orderHistory(self):
        self.win1 = Toplevel(self.win)
        self.win1.geometry('600x300')
        self.win1.title('Order History')
        self.win1.grab_set()
        self.orderids = [x["OrderID"] for x in self.orderlist]
        self.orderids.sort()

        self.combobox40 = ttk.Combobox(self.win1, values=self.orderids, width=30, state="readonly")
        self.combobox40.pack(pady=15)
        self.combobox40.set("select order ID")
        
        btn410 = Button(self.win1, text='Get Order', borderwidth=2, width=12, command=self.getOrder)
        btn410.pack(pady=10)

        self.frame410 = Frame(self.win1)
        self.frame410.pack()

        t1=''
        t2=''
        t3=''
        t4=''
        t5=''

        self.label420 = Label(self.frame410, text=t1, font=('Arial, 12'))
        self.label420.grid(row=0, column=0)
        self.label421 = Label(self.frame410, text=t2, font=('Arial, 12'))
        self.label421.grid(row=0, column=1)
        self.label422 = Label(self.frame410, text=t5, font=('Arial, 12'))
        self.label422.grid(row=0, column=2)

        lab420 = Label(self.frame410, text=' ', font=('Arial, 8'))
        lab420.grid(row=1, column=0)
        
        self.label423 = Label(self.frame410, text=t3, font=('Arial, 12'))
        self.label423.grid(row=2, column=0, columnspan=3)

        lab421 = Label(self.frame410, text=' ', font=('Arial, 8'))
        lab421.grid(row=3, column=0)
        
        self.label424 = Label(self.frame410, text=t4, font=('Arial, 12'))
        self.label424.grid(row=4, column=0, columnspan=3)

    def getOrder(self):        
        ordid = self.combobox40.get()

        req_ord = {}

        for order in self.orderlist:
            if order['OrderID'] == ordid:
                req_ord = order
                break

        if req_ord=={}:
            self.label420.config(text='', fg='black')
            self.label421.config(text='', fg='black')
            self.label424.config(text='', fg='black')
            self.label422.config(text='', fg='black')
            self.label423.configure(text='Select valid Order ID', fg='red')

        else:
            t1 = 'Order ID: ' + req_ord['OrderID']
            t2 = '      Customer Name: ' + req_ord['CustomerName']
            t3 = 'Items Ordered: ' + req_ord['ItemsOrdered']
            t4 = 'Total Cost: ' + req_ord['TotalCost']
            t5 = '      Status: ' + req_ord['Status']

            self.label420.config(text=t1, fg='black')
            self.label421.config(text=t2, fg='black')
            self.label423.config(text=t3, fg='black')
            self.label424.config(text=t4, fg='black')
            self.label422.config(text=t5, fg='black')
        

    def trackord_admain(self):
        self.frame4.destroy()
        self.frame40.destroy()
        self.frame41.destroy()
        self.admin_main()
        


    def manage_menu(self):
        self.win.title("Manage menu")
        
        self.frame2.destroy()
        self.label2.destroy()

        self.win.configure(bg='light grey')

        self.frame3 = Frame(self.win, bg='light grey')
        self.frame30 = Frame(self.win, bg='light grey')
        self.frame3.grid(row=0, column=0)
        self.frame30.grid(row=0, column=2)        

        label33 = Label(self.frame3, text='Current Menu', font=('Arial, 60'), bg='light grey')
        label33.grid(row=0, column=1, columnspan=2)

        lab3 = Label(self.frame3, text=' ', font=('Arial, 22'), bg='light grey')
        lab3.grid(row=1, column=0, columnspan=2)
        lab30 = Label(self.frame3, text='        ', font=('Arial, 18'), bg='light grey')
        lab30.grid(row=0, column=0)
        lab33 = Label(self.frame3, text='                                  ', font=('Arial, 18'), bg='light grey')
        lab33.grid(row=0, column=3)

        
        counter = 3
        items = self.menu.get_menu()

        def sortdict(d):
            k = list(d.keys())
            k1 = list(k)

            d1 = {}
            for item in k1:
                d1[item] = d[item].get_price()

            v1 = list(d1.values())
        
            l = []
        
            while k:
                m = min(v1)
                for i in k1:
                    if d1[i] == m:
                        l.append(i)
                        v1.remove(d1[i])
                        k.remove(i)
        
            return l


        listbox30 = Listbox(self.frame3, height = 15, width = 38, borderwidth=0, font=('Arial, 24'), bg='light grey')
        c = 1
        for i in sortdict(items):
            name = i
            price = ((self.menu.get_menu())[i]).get_price()
            text = name + '...............' + str(price)
            listbox30.insert(c, text)
            c+=1

        listbox30.grid(row=3, column=1, columnspan=2)
        

        lab34 = Label(self.frame30, text=' ', font=('Arial, 58'), bg='light grey').pack()
        btn3 = Button(self.frame30, text='Add new item', font=('Arial, 30'), bg='light green', width=12, command=self.add).pack()

        lab31 = Label(self.frame30, text=' ', font=('Arial, 38'), bg='light grey').pack()
        btn30 = Button(self.frame30, text='Delete item', font=('Arial, 30'), bg='red', width=12, command=self.delete).pack()

        lab32 = Label(self.frame30, text=' ', font=('Arial, 38'), bg='light grey').pack()
        btn31 = Button(self.frame30, text='Change price', font=('Arial, 30'), bg='yellow', width=12, command=self.change).pack()

        lab36 = Label(self.frame30, text=' ', font=('Arial, 38'), bg='light grey').pack()
        btn31 = Button(self.frame30, text='<-- BACK', font=('Arial, 20'), width=12, command=self.manmenu_admain).pack()

    def add(self): # executes after clicking 'add item' button in manage menu
        self.win1 = Tk()
        self.win1.geometry('300x150')
        self.win1.title('Add item')

        lab310 = Label(self.win1, text=' ', font=('Arial, 8')).grid(row=0, column=0)

        label310 = Label(self.win1, text='Item name: ', font=('Arial, 10'))
        self.e3 = Entry(self.win1)
        label310.grid(row=1, column=1)
        self.e3.grid(row=1, column=2)

        lab311 = Label(self.win1, text=' ', font=('Arial, 4')).grid(row=2, column=0)

        label311 = Label(self.win1, text='Price: ', font=('Arial, 10'))
        self.e30 = Entry(self.win1)
        label311.grid(row=3, column=1)
        self.e30.grid(row=3, column=2)

        self.lab312 = Label(self.win1, text=' ', font=('Arial, 10'))
        self.lab312.grid(row=4, column=2)

        btn310 = Button(self.win1, text='Add', font=('Arial, 8'), width=10, command=self.additem)
        btn310.grid(row=5, column=2)

    def delete(self): # executes after clicking 'delete item' button in managa menu
        self.win1 = Tk()
        self.win1.geometry('300x150')
        self.win1.title('Delete item')

        items = list(self.menu.get_menu().keys())
        items.sort()

        self.combobox3 = ttk.Combobox(self.win1, values=items, width=30, state="readonly")
        self.combobox3.pack(pady=15)
        self.combobox3.set("select item")

        self.lab300 = Label(self.win1, text=' ', font=('Arial, 10'))
        self.lab300.pack()

        btn300 = Button(self.win1, text='Delete', borderwidth=2, width=10, command=self.deleteitem)
        btn300.pack(pady=10)

    def change(self): # executes after clicking 'change price' button in manage menu
        self.win1 = Tk()
        self.win1.geometry('300x150')
        self.win1.title('Change price')

        items = list(self.menu.get_menu().keys())
        items.sort()

        self.frame331 = Frame(self.win1)
        self.frame331.grid(row=0, column=1)

        self.frame332 = Frame(self.win1)
        self.frame332.grid(row=0, column=0)

        lab331 = Label(self.frame332, text='       ', font=('Arial, 18')).pack()

        self.combobox330 = ttk.Combobox(self.frame331, values=items, width=25, state="readonly")
        self.combobox330.pack(padx=15)
        self.combobox330.set("select item")

        #lab330 = Label(frame331, text='Old price:', font=('Arial, 10'))
        #lab330.pack()

        self.frame330 = Frame(self.win1)
        self.frame330.grid(row=1, column=0, columnspan=2)

        lab332 = Label(self.frame330, text=' ', font=('Arial, 2')).grid(row=0, column=0)
                    
        label330 = Label(self.frame330, text='New price:', font=('Arial, 10')).grid(row=1, column=0)

        self.e330 = Entry(self.frame330, width=30)
        self.e330.grid(row=1, column=1)

        self.lab333 = Label(self.frame330, text=' ', font=('Arial, 10'))
        self.lab333.grid(row=2, column=1)

        btn330 = Button(self.frame330, text='Change', font=('Arial, 8'), command=self.changeprice)
        btn330.grid(row=3, column=1)

    def additem(self): # adds item to csv file and updates menu
        itemname = self.e3.get()
        itemprice = self.e30.get()

        if itemname.capitalize() in self.menu.get_menu():
            self.lab312.configure(text='Item already exists', fg='red')

        else:
            try:
                itemprice1 = float(itemprice)
                self.win1.destroy()
                self.menu.add_item(itemname.capitalize(), float(itemprice))
                self.frame3.destroy()
                self.frame30.destroy()
                self.manage_menu()
            except ValueError:
                self.lab312.configure(text='Enter valid price', fg='red')

    def deleteitem(self): # deletes item from csv file and updates menu
        item = self.combobox3.get()

        if item.capitalize() in self.menu.get_menu():
            self.win1.destroy()
            self.menu.remove_item(item.capitalize())
            self.frame3.destroy()
            self.frame30.destroy()
            self.manage_menu()

        else:
            self.lab300.configure(text="Choose valid item", fg='red')

    def changeprice(self): # changes price of item in csv file and updates menu
        itemname = self.combobox330.get()
        newprice = self.e330.get()

        if itemname in self.menu.get_menu():
            try:
                newprice1 = float(newprice)
                self.win1.destroy()
                self.menu.remove_item(itemname)
                self.menu.add_item(itemname, float(newprice))
                self.frame3.destroy()
                self.frame30.destroy()
                self.manage_menu()
            except ValueError:
                self.lab333.configure(text='Enter valid price', fg='red')

        else:
            self.lab333.configure(text='Choose valid item', fg='red')

    def manmenu_admain(self):
        self.frame3.destroy()
        self.frame30.destroy()
        self.admin_main()
        

if __name__ == "__main__":
    root = Tk()
    RestaurantUI(root)
    root.mainloop()
