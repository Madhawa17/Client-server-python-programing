import socket

from server import SERVER_PORT,SERVER_IP

import os

def register_user():
    print("Register Now")
    username_info = input("user Name : ")
    password_info = input("User ID : ")
    file = open(username_info, "w")
    file.write(username_info + "\n")
    file.write(password_info)
    file.close()
    print("Registration Successful")
    login_verify()



def login_verify():
    global password
    print("Please login Now")
    username = input("User Name : ")
    password = input("Password : ")

    list_of_files=os.listdir()
    if username in list_of_files:
        file1=open(username,"r")
        verify=file1.read().splitlines()
        if password in verify:
            print("Login Successfull!!")
            connect()
        else:
            print("Password has not been recognised.please register")
    else:
        print("User not found")
        login_verify()

def connect():

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((SERVER_IP, SERVER_PORT))

    client_socket.send(password.encode())
    response = client_socket.recv(1024).decode()
    print(response)
    while True:
        code = input('Enter stock code: ').upper()
        amount = input('Enter bid amount: ')
        client_socket.send(f'{code} {amount}'.encode())

        response = client_socket.recv(1024).decode()
        print(response)




while True:
    login_register = input("Enter 'login / register' : ")

    if 'login' in login_register:
        login_verify()

    elif "register" in login_register:
        register_user()

    else:
        print("Invalid command try again")



