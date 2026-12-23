import socket
import sys
import threading
import time
from typing import Dict

import pandas as pd

SERVER_PORT = 2021
SERVER_IP = 'localhost'

accepting = True


class Bid:
    def __init__(self, uid, bid, when):
        self.uid = uid
        self.bid = bid
        self.when = when


class Stock:

    code: str

    def __init__(self, code, base, security, profit, end):
        self.code = code
        self.base = base
        self.security = security
        self.profit = profit
        self.end = end
        self.current = base
        self.bids = []

    def bid(self, uid, bid):

        if self.end < time.time():
            return f"Invalid Bid {self.code} {bid}"

        if self.current >= bid:
            return "Invalid Bid"

        self.current = bid
        self.bids.append(Bid(uid, bid, time.time()))

        file = open("SYM.txt", "a")  # append mode
        file.write(f"{time.time()} | {self.code.ljust(6)} | {uid} | {bid}\n")
        file.close()

        return f"Successfully Bided! {self.code} {bid}"

        bid()


stocks: Dict[str, Stock] = {}

def get_dict():
    r = "Stock Code | Bid\n"

    for key in stocks.keys():
        stock = stocks.get(key)
        r += f"{stock.code.ljust(10)} | {stock.current}\n"

    return r

def handle_client(client_socket, client_id):
    client_socket.send(get_dict().encode())

    while True:
        data = client_socket.recv(1024).decode()
        args = data.split()

        code, amount = args
        amount = float(amount)
        if code in stocks:
            client_socket.send(stocks.get(code).bid(client_id, amount).encode())

        else:
            client_socket.send(f"Invalid Stock Code {code}")


def main():
    t = 4

    try:
        a = int(sys.argv[1])
        if a > 2:
            t = a
    except:
        pass

    print(t)

    end = time.time() + (t * 60)
    data = pd.read_csv('stocks.csv')

    data = data.to_dict()
    length = len(data['Stock Code'])

    for i in range(0, length):
        stocks[data['Stock Code'][i]] = Stock(data['Stock Code'][i], data['Base price'][i], data['Stock Security'][i],
                                              data['Profit'][i], end)

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((SERVER_IP, SERVER_PORT))
    server_socket.listen()

    clients = {}

    while True:
        client_socket, client_address = server_socket.accept()
        client_id = client_socket.recv(1024).decode()
        clients[client_id] = client_socket

        thread = threading.Thread(target=handle_client, args=(client_socket, client_id))
        thread.start()


if __name__ == '__main__':
    main()
