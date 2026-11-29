#!/usr/bin/env python3
"""
Remote Network Monitor (Assignment Part 2)
"""
import sys
import json
import socket
import struct
import localmon     # my part 1 functions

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
    
    if len(header) != 5:    # check header length
        return "invalid header"
    msgType, length = struct.unpack("!BI", header)

    if msgType != 1 and msgType != 2:   
        return "unsupported message type"
    
    if length > 1000000:       # fixed max 1 MB
        return "invalid length"

    dataInBytes = recvAll(sock, length)
    if len(dataInBytes) != length:
        return "incomplete message"

    try:
        dataStr = dataInBytes.decode('UTF-8')
        return json.loads(dataStr)
    except Exception:
        return "malformed JSON"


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

        try:
            # receive the request and check it
            request = recvMessage(connectSock)
            print("Received:", request)

            if request != {"request": "network"}:
                print("Bad request")
            else:
                # get the network info using part 1 functions
                reply = {}
                reply["hostname"] = localmon.getHostname()
                reply["interfaces"] = localmon.getInterfaces()
                reply["addresses"] = localmon.getAddresses()
                reply["routes"] = localmon.getRoutes()

                # send the reply (2 = response)
                sendMessage(connectSock, 2, reply)
                print("sent network info")

        except Exception as err:
            print("Error:", err)

        connectSock.close()

elif mode == "-t":
    # this is the client
    clientSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        clientSock.connect((serverIP, serverPort))
        print("Connected to", serverIP, "port", serverPort)

        # send the request (1 = request)
        request = {"request": "network"}
        sendMessage(clientSock, 1, request)

        # receive the reply
        reply = recvMessage(clientSock)

    except OSError as err:          # connection fail (lesson 9)
        print("Connection failed:", err)

    clientSock.close()

    # display and save using part 1 functions
    localmon.displayInfo(reply)
    localmon.writeJson(reply, "remote_network.json")

    # show how many bytes of json received
    replyBytes = json.dumps(reply).encode('UTF-8')
    print("received", len(replyBytes), "bytes of JSON")
    print("run successfully")