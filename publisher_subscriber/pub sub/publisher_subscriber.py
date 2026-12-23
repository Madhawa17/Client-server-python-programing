import json
import socket
import threading
import time
import tkinter as tk
from time import sleep
from tkinter import messagebox, ttk
from tkinter import *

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
    global client

    SERVER = "localhost"
    PORT = 2022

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
        messagebox.showinfo("Success", response,command = page1.tkraise())

    else:
        messagebox.showerror("Error", response)
        client.close()

def seller_buyer():

    mainF = Frame(page1)
    mainF.place(height=500,width=500)

    seller_buyerF = Frame(mainF,bg='#CBCBCC')
    seller_buyerF.place(x=100,y=65,height=300,width=300)

    seller_botton = Button(page1, text="Subscriber", fg='white', bg='blue', border=1, command=lambda :start_communication(client))
    seller_botton.place(x=150, y=140, height=35, width=200)

    seller_botton2 = Button(page1, text="Publisher", fg='white', bg='blue', border=1, command=lambda: start_communication2(client))
    seller_botton2.place(x=150, y=230, height=35, width=200)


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

messages = []
responses = []

def show_response():
    if len(responses) > 0:
        response = responses[0]
        responses.pop(0)
        messagebox.showinfo("Server", response)
        message_listbox.insert(tk.END, response)

    root.after(500, show_response)

def communicate(client):

    global root

    while True:
        if len(messages) > 0:
            message = messages[0]
            messages.pop(0)

        else:
            message = "HI"

        client.send(message.encode())
        response = client.recv(1024).decode()
        if response != "HI":
            responses.append(response)

        time.sleep(0.6)


def start_communication(client):
    win.destroy()

    thread = threading.Thread(target=communicate, args=(client, ))
    thread.start()

    global message_entry
    global message_listbox
    global entry
    global root

    def send_message():
        message = 'SUB' + ' ' + entry.get()
        messages.append(message)

        entry.delete(0, tk.END)


    root = tk.Tk()
    root.geometry("500x600")
    root.title("pub-Sub")

    entry = tk.Entry(root)
    entry.place(x=100, y=450,height=35, width = 150)

    button = ttk.Button(root, text="Subscribe", command=send_message)
    button.place(x=257, y=450,height=35, width = 100)


    message_listbox = tk.Listbox(root)
    message_listbox.place(x=100, y=10, width=300, height=400)

    root.after(500, show_response)


def start_communication2(client):
    win.destroy()

    thread = threading.Thread(target=communicate, args=(client, ))
    thread.start()

    global message_entry
    global message_listbox
    global entry
    global root

    def send_message1():
        message1 = 'PUB' + ' ' + entry.get()+ ' ' +"'"+ entry2.get()+ "'"+ ' ' +entry3.get()
        messages.append(message1)

        entry.delete(0, tk.END)

    root = tk.Tk()
    root.geometry("500x600")
    root.title("pub-Sub")

    entry = tk.Entry(root)
    entry.place(x=70, y=450,height=35, width = 70)

    entry2 = tk.Entry(root)
    entry2.place(x=160, y=450,height=35, width = 70)

    entry3 = tk.Entry(root)
    entry3.place(x=250, y=450,height=35, width = 70)

    button = ttk.Button(root, text="Publisher", command=send_message1)
    button.place(x=340, y=450,height=35, width = 100)

    message_listbox = tk.Listbox(root)
    message_listbox.place(x=100, y=10, width=300, height=400)

    root.after(500, show_response)


page2.tkraise()
win.geometry("500x500")
win.title("darazz")
win.resizable(False, False)
win.mainloop()
