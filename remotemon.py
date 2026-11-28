#!/usr/bin/env python3
"""
Remote Network Monitor (Assignment Part 2)
"""
import sys
import json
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

        # receive the request
        dataInBytes = connectSock.recv(1024)
        requestStr = dataInBytes.decode('UTF-8')
        request = json.loads(requestStr)
        print("Received:", request)

        # send the reply
        reply = {"hostname": "test"}
        replyStr = json.dumps(reply)
        dataOutBytes = replyStr.encode('UTF-8')
        connectSock.sendall(dataOutBytes)

        connectSock.close()

elif mode == "-t":
    # this is the client
    clientSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    clientSock.connect((serverIP, serverPort))
    print("Connected to", serverIP, "port", serverPort)

    # send the request
    request = {"request": "network"}
    requestStr = json.dumps(request)
    dataOutBytes = requestStr.encode('UTF-8')
    clientSock.sendall(dataOutBytes)
    print("Sent", len(dataOutBytes), "bytes to server") # check bytes size

    # receive the reply
    dataInBytes = clientSock.recv(1024)
    replyStr = dataInBytes.decode('UTF-8')
    reply = json.loads(replyStr)
    print("Server reply:", reply)

    clientSock.close()