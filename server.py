import socket
from _thread import *

host = '0.0.0.0'
port = 44576
ThreadCount = 0

connections = {}

def client_handler(connection, address):
    global connections
    while True:
        data = connection.recv(4096)
        message = data.decode('utf-8')
        if message == 'STOP':
            break
        reply = f'{message}#'
        print(message)
        for ip in connections.keys():
            if ip[0] != address[0]:
                connections[ip].sendall(str.encode(reply))
    connections.pop(ip)
    connection.close()

def accept_connections(ServerSocket):
    global connections
    Client, address = ServerSocket.accept()
    connections[address] = Client
    print('Connected to: ' + address[0] + ':' + str(address[1]))
    start_new_thread(client_handler, (Client, address, ))

def start_server(host, port):
    ServerSocket = socket.socket()
    try:
        ServerSocket.bind((host, port))
    except socket.error as e:
        print(str(e))
    print(f'Server is listing on the port {port}...')
    ServerSocket.listen()

    while True:
        accept_connections(ServerSocket)
start_server(host, port)
