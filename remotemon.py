#!/usr/bin/env python3
"""
Remote Network Monitor (Assignment Part 2)
"""
import sys
import json
import socket
import struct
import localmon     # my p1art 1 functions

serverIP = "127.0.0.1"
serverPort = 7777


def sendMessage(sock, msgType, data):
    dataStr = json.dumps(data)
    dataOutBytes = dataStr.encode('UTF-8')

    # header
    header = struct.pack("!BI", msgType, len(dataOutBytes))
    sock.sendall(header + dataOutBytes)


def recvAll(sock, length): # lesson 7
    # keep receiving until we have exactly length bytes
    data = b''
    while len(data) < length:
        moreData = sock.recv(length - len(data))
        if not moreData:        # connection closed
            break
        data += moreData
    return data


def recvMessage(sock):
    # read the 5 byte header
    header = recvAll(sock, 5)
    msgType, length = struct.unpack("!BI", header)

    dataInBytes = recvAll(sock, length)
    dataStr = dataInBytes.decode('UTF-8')
    return json.loads(dataStr)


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
        request = recvMessage(connectSock)
        print("Received:", request)

        # get the network info using the Part 1 functions
        reply = {}
        reply["hostname"] = localmon.getHostname()
        reply["interfaces"] = localmon.getInterfaces()
        reply["addresses"] = localmon.getAddresses()
        reply["routes"] = localmon.getRoutes()

        # send the reply (2 = response)
        sendMessage(connectSock, 2, reply)
        print("Sent network info")

        connectSock.close()

elif mode == "-t":
    # this is the client
    clientSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    clientSock.connect((serverIP, serverPort))
    print("Connected to", serverIP, "port", serverPort)

    # send the request (1 = request)
    request = {"request": "network"}
    sendMessage(clientSock, 1, request)

    # receive the reply
    reply = recvMessage(clientSock)
    clientSock.close()

    # display and save using part 1 functions
    localmon.displayInfo(reply)
    localmon.writeJson(reply, "remote_network.json")

    # show how many bytes of json received
    replyBytes = json.dumps(reply).encode('UTF-8')
    print("received", len(replyBytes), "bytes of JSON")