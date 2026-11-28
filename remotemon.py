#!/usr/bin/env python3
"""
Remote Network Monitor (Assignment Part 2)
"""
import sys
import socket

serverIP = "127.0.0.1"
serverPort = 7777

mode = sys.argv[1]

if mode == "-r":
    # this is the server
    serverSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serverSock.bind(("", serverPort))
    serverSock.listen(1)
    print("Wainting for connection on port", serverPort)

    connectSock, addr = serverSock.accept()
    print("Connection with", addr)

    message = connectSock.recv(1024).decode()
    print("Received:", message)

    connectSock.close()
    serverSock.close()

elif mode == "-t":
    # this is the client
    clientSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    clientSock.connect((serverIP, serverPort))
    print("Connected to", serverIP, "port", serverPort)

    clientSock.sendall("get_network_info".encode())

    clientSock.close()
