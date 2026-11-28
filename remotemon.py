#!/usr/bin/env python3
"""
Remote Network Monitor (Assignment Part 2)
"""
import sys
import socket

serverIP = "127.0.0.1"
serverPort = 7777

mode = sys.argv[1] # check first argument

if mode == "-r":
    # this is the server
    serverSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serverSock.bind(("", serverPort))
    serverSock.listen(1)
    print("Waiting for connection on port", serverPort)

    while True:
        connectSock, addr = serverSock.accept()
        print("Connection with", addr)
        message = connectSock.recv(1024).decode()
        print("Received:", message)
        connectSock.sendall("hello from the server".encode())
        
        connectSock.close()

elif mode == "-t":
    # this is the client
    clientSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    clientSock.connect((serverIP, serverPort))
    print("Connected to", serverIP, "port", serverPort)
    clientSock.sendall("get_network_info".encode())
    
    reply = clientSock.recv(1024).decode()
    print("From server:", reply)
    
    clientSock.close()
