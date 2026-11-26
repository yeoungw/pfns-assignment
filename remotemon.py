#!/usr/bin/env python3
"""
Remote Network Monitor (Assignment Part 2)

"""
import socket

serverIP = "127.0.0.1"
serverPort = 7777

serverSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serverSock.bind(("", serverPort))
serverSock.listen(1)
print("Listening on port", serverPort)

connectSock, addr = serverSock.accept()
print("Connection with", addr)

connectSock.close()
serverSock.close()