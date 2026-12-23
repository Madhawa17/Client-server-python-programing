import csv
import json
import socket
import sys
import threading
import time

stock_codes = []
stocks = {}
bids = {}

messages = {}
subscriptions = {}


def read_csv():
    with open("res/stocks.csv", newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            code = row['Stock code']
            stock_codes.append(code)
            stocks[code] = row


def handle_client(conn, addr, port):
    print(f"[NEW CONNECTION] {addr} connected.")

    _type = conn.recv(1024).decode().strip()
    username = conn.recv(1024).decode().strip()
    password = conn.recv(1024).decode().strip()

    with open('res/users.csv', mode='r') as file:
        reader = csv.DictReader(file)
        users = list(reader)
        user = next((u for u in users if u['username'] == username), None)

    if user:
        if _type == "LOGIN":
            if user['password'] == password:
                user_id = user['ID']
                conn.send("Login successful!\n".encode())
            else:
                conn.send("Incorrect password!\n".encode())
                conn.close()
                return

        else:
            conn.send("Username already exists!\n".encode())
            conn.close()
            return
    else:
        if _type != "LOGIN":
            with open('res/users.csv', mode='a', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=['ID', 'username', 'password'])
                user_id = len(users) + 1
                writer.writerow({'ID': user_id, 'username': username, 'password': password})
            conn.send("Registration successful!\n".encode())

        else:
            conn.send("Username does not exist!\n".encode())
            conn.close()
            return
    if port == PORT_1:
        conn.send(json.dumps(stocks).encode())
    start_messaging(conn, addr, user_id, port)


def start_messaging(conn, addr, user_id: int, port: int):
    while True:
        msg: str = conn.recv(1024).decode()
        if not msg:
            break
        print(f"[{addr} | {user_id}] {msg}")

        if port == PORT_1:
            command = msg.split(" ")
            code = command[0]
            try:
                amount = float(command[1])
            except:
                amount = 0

            if code in stock_codes:
                stock = stocks[code]
                if code in bids:
                    bid = bids[code]
                else:
                    bid = {
                        "amount": 0,
                        "time": 0
                    }

                    bids[code] = bid

                current_bid: float = bid["amount"]
                bid_time: float = bid["time"]

                if current_bid >= amount:
                    conn.send(f"Invalid Bid {code} {amount}".encode())
                else:
                    t = time.time()

                    if end_time > t or (bid_time + 60) > t:

                        print([end_time, bid_time, t])

                        bid["amount"] = amount
                        bid["time"] = t

                        bids[code] = bid

                        with open('res/bids.csv', mode='a', newline='') as file:
                            writer = csv.DictWriter(file, fieldnames=["Time", 'Stock code', 'User', 'Bid'])
                            writer.writerow({"Time": bid["time"], 'Stock code': code, 'User': user_id, 'Bid': amount})

                        users = subscriptions.get(code, [])
                        for user in users:
                            put_message(user, f"{code} BID {amount}")

                        conn.send(f"Successfully Bided! {code} {amount}".encode())
                    else:
                        conn.send(f"Invalid Bid {code} {amount}".encode())
            else:
                conn.send(f"Invalid Stock Code {code}".encode())

        else:
            command = msg.split(" ")
            if command[0] == "PUB":
                code = command[1]
                if code in stock_codes:
                    stock = stocks[code]
                    if stock['Stock Security'] == command[-1]:
                        information = " ".join(command[2:-1])
                        put_message(user_id, f"Successfully Published! {code} {information}")

                        users = subscriptions.get(code, [])
                        for user in users:
                            put_message(user, f"{code} \"{information}\"")


                    else:
                        put_message(user_id, f"Invalid Security Code {code}")
                else:
                    put_message(user_id, f"Invalid Stock Code {code}")
            elif command[0] == "SUB":
                ms = []

                for code in command[1:]:
                    if code in stock_codes:
                        us = subscriptions.get(code, [])
                        if user_id not in us:
                            us.append(user_id)
                            subscriptions[code] = us

                        ms.append(f"Successfully Subscribed! {code}")
                    else:
                        ms.append(f"Invalid Code {code}")

                if len(ms) > 0:
                    put_message(user_id, " ".join(ms))

            msg_ = messages.get(user_id, [])
            if len(msg_) > 0:
                conn.send(f"{msg_[0]}".encode())
                msg_.pop(0)

            else:
                conn.send(f"HI".encode())

    conn.close()


def put_message(user_id, message):
    m = messages.get(user_id, [])
    m.append(message)
    messages[user_id] = m


def start():
    thread1 = threading.Thread(target=start_1)
    thread1.start()
    thread2 = threading.Thread(target=start_2)
    thread2.start()


def start_1():
    server_1.listen()
    print(f"[LISTENING] Server is listening on {SERVER}:{PORT_1}")
    while True:
        conn, addr = server_1.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr, PORT_1))
        thread.start()


def start_2():
    server_2.listen()
    print(f"[LISTENING] Server is listening on {SERVER}:{PORT_2}")
    while True:
        conn, addr = server_2.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr, PORT_2))
        thread.start()


read_csv()
try:
    end_time = time.time() + int(sys.argv[1])
except:
    end_time = time.time() + 600

SERVER = "localhost"
PORT_1 = 2021
PORT_2 = 2022
ADDR_1 = (SERVER, PORT_1)
ADDR_2 = (SERVER, PORT_2)

server_1 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_1.bind(ADDR_1)

server_2 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_2.bind(ADDR_2)

print("[STARTING] Server is starting...")
start()
