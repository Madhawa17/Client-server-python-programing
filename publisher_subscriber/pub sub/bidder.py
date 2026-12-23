import json
import socket
import tkinter as tk
from time import sleep
from tkinter import messagebox, ttk
from tkinter import *
from PIL import Image,ImageTk
import os

win = tk.Tk()
from tkinter import font

font1 = font.Font(family='Georgia', size='8', weight='bold')
font2 = font.Font(family='calibri', size='28')

page1 = Frame(win)
page2 = Frame(win, bg='#CBCBCC')

page1.place(height=500,width=500)
page2.place(height=500,width=500)


def login():
    authenticate("LOGIN")


def register():
    authenticate("REGISTER")



def authenticate(_type):
    global username_entry
    global password_entry

    SERVER = "localhost"
    PORT = 2021

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((SERVER, PORT))

    sleep(0.5)

    username = username_entry.get()
    password = password_entry.get()


    client.send(_type.encode())
    client.send(username.encode())
    client.send(password.encode())
    response = client.recv(1024).decode()

    if "successful" in response:
        messagebox.showinfo("Success", response)
        start_communication(client)
    else:
        messagebox.showerror("Error", response)
        client.close()

def seller_buyer():


    mainF = Frame(page1)
    mainF.place(height=500,width=500)

    seller_buyerF = Frame(mainF,bg='#CBCBCC')
    seller_buyerF.place(x=100,y=65,height=300,width=300)

    seller_botton = Button(page1,text="Buyer",fg='white',bg='blue',border=1,command=lambda:page2.tkraise())
    seller_botton.place(x=150,y=140,height=35,width=200)

    seller_botton2 = Button(page1, text="seller", fg='white', bg='blue', border=1,command=lambda:[page2.tkraise()])
    seller_botton2.place(x=150, y=230, height=35, width=200)

    lb = Label(page1, text="Wellcome!",bg='#CBCBCC',font=('calibr',15))
    lb.place(x=185, y=100)

    lb1 = Label(page1, text="OR",bg='#CBCBCC')
    lb1.place(x=240, y=192)

seller_buyer()



def login_W():

    global username_entry
    global password_entry
    global bid_code
    global user_name

    user_name=StringVar()
    bid_code=StringVar()

    sellerF = Frame(page2,bg='white')
    sellerF.place(x=100,y=65,height=300,width=300)

    username_entry = Entry(page2,textvariable=user_name,border=1,bg='#dddddd',fg='#929292')
    username_entry.place(x=150, y=120, height=35, width=200)
    password_entry_Placeholder = Label(page2, text="User Name", bg='#dddddd', fg='#929292')
    password_entry_Placeholder.place(x=218, y=126)
    password_entry_Placeholder.bind('<Button-1>', lambda e: username_entry.focus())

    password_entry = Entry(page2,textvariable=bid_code ,border=1,bg='#dddddd',fg='#929292')
    password_entry.place(x=150, y=164, height=35, width=200)
    password_entry_Placeholder = Label(page2,text="Bid Code",bg='#dddddd',fg='#929292')
    password_entry_Placeholder.place(x=220, y=170)
    password_entry_Placeholder.bind('<Button-1>',lambda e:username_entry.focus())

    lb2 = Label(page2, text="OR", bg='white', font=font1)
    lb2.place(x=240, y=250)

    lb3 = Label(page2, text="LOGIN", bg='#CBCBCC', font=('calibr',25,'bold'))
    lb3.place(x=200, y=20)

    Register_botton = Button(page2, text="Register", fg='white', bg='blue', border=1,command=lambda:register())
    Register_botton.place(x=150, y=280, height=35, width=200)

    Login_botton = Button(page2, text="Login", fg='white', bg='blue', border=1,command=lambda:login())
    Login_botton.place(x=150, y=210, height=35, width=200)
login_W()


def start_communication(client):
    win.destroy()

    global message_entry
    global message_listbox
    global entry

    def send_message():
        message = entry1.get() + " " + entry2.get()

        client.send(message.encode())

        message = client.recv(1024).decode()

        def extend_timer():
            global time_label
            seconds = seconds_2
            seconds += 10
            minutes = seconds // 60
            seconds = seconds % 60
            time_label.config(text="{:02d}:{:02d}".format(minutes, seconds))
            return seconds

        def create_timer_window():
            global time_label
            global extend_timer
            seconds = 30

            timer_window = tk.Toplevel()
            timer_window.title("Timer")

            time_label = tk.Label(timer_window, font=("Arial", 24), text="01:00")
            time_label.pack(pady=10)

            def update_timer():
                global seconds_2
                nonlocal seconds
                seconds_2 = seconds
                if seconds > 0:
                    seconds_2 = seconds
                    seconds -= 1
                    minutes = seconds // 60
                    seconds = seconds % 60
                    time_label.config(text="{:02d}:{:02d}".format(minutes, seconds))
                    time_label.after(1000, update_timer)
                else:
                    timer_window.destroy()
                    create_time_over_window()
            update_timer()

        def create_time_over_window():

            # Get all the items in the listbox
            items = message_listbox.get(0, tk.END)

            # Extract the integer numbers from the items
            int_items = []
            for item in items:
                words = item.split()
                for word in words:
                    try:
                        num = float(word)
                        int_items.append(num)
                    except ValueError:
                        pass

            # If no integer numbers are found, display a message
            if len(int_items) == 0:
                print("No integer numbers found.")
                return

            int_window = tk.Tk()
            int_window.geometry("400x300")

            # Create a label to display the integer values
            int_label = tk.Label(int_window,font=('calibr',17,'bold') ,text="  ......Congratulation.....")
            int_label.place(x=55, y=30)
            int_label2 = tk.Label(int_window, font=('calibr', 17, 'bold'),text=" The Winning bid Price")
            int_label2.place(x=55, y=60)

            # Create a listbox to display the integer values
            int_listbox = tk.Listbox(int_window,font=('calibr',15,'bold'))
            int_listbox.place(x=160, y=150,height=32,width=50)

            # Add the integer values to the listbox
            for int_item in int_items:
                int_item = max(int_items)
                int_listbox.insert(tk.END, int_item)

            def close_window():
                int_window.destroy()

            int_window.after(10000, close_window)  # Close window after 10 seconds

        def open_timer():
            create_timer_window()


        result2 = messagebox.showinfo("Server", message)
        if result2:
            values = message_listbox.get(0, tk.END)
            result = [item.replace('Successful ', '') for value in values for item in value.split() if item.isupper()]
            print(result)
            print(message)
            word = entry1.get()
            if word in result:
                if "Successfully Bided!" in message:
                    print("extend_time")
                    extend_timer()
            else:
                if "Successfully Bided!" in message:
                    open_timer()
        message_listbox.insert(tk.END, message)
        entry1.delete(0, tk.END)
        entry2.delete(0, tk.END)

    root = tk.Tk()
    root.geometry("900x600")
    root.title("Stocks")

    tree = ttk.Treeview(root)

    cols = ("Stock code", "Stock name", "Base price", "Profit")

    tree["columns"] = cols
    tree.column("#0", width=0, stretch=False)

    for col in cols:
        tree.column(col, width=100)
        tree.heading(col, text=col)

    tree.place(x=100, y=0, height=400)

    scrollbar = ttk.Scrollbar(root, orient="vertical", command=tree.yview)
    scrollbar.place(x=500, y=0,height=35, width=200)

    tree.configure(yscrollcommand=scrollbar.set)
    entry1 = tk.Entry(root)
    entry1.place(x=100, y=450, width=100,height=35)

    entry2 = tk.Entry(root)
    entry2.place(x=220, y=450, width=100,height=35)

    button = ttk.Button(root, text="bid", command=send_message)
    button.place(x=340, y=450,height=35, width= 100)

    message_listbox = tk.Listbox(root)
    message_listbox.place(x=550, y=0, width=300, height=400)

    stocks: dict = json.loads(client.recv(10240).decode())

    for code in stocks.keys():
        values = []
        for col in cols:
            values.append(stocks[code][col])

        tree.insert("", "end", values=values)

    root.mainloop()

page1.tkraise()
win.geometry("500x500")
win.title("darazz")
win.resizable(False, False)
win.mainloop()


