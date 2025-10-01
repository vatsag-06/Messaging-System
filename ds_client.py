# Vatsa Gupta
# vatsag@uci.edu
# 88321416

'''
This module basically handles all communications
with the server and sends messages to perform
various tasks like sending messages, changing bio
connecting to the server etc
'''


import socket
from collections import namedtuple
import ds_protocol


S = namedtuple('S', ['client', 'send', 'recv'])


def start_client(host_address, host_port):
    '''
    Connects to the server
    '''
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host_address, host_port))
        return make_file(client)


def make_file(c):
    '''
    returns the send, receive and client files
    as a namedtuple
    '''
    sendf = c.makefile("w")
    recvf = c.makefile("r")
    return S(client=c, send=sendf, recv=recvf)


def send(server: str, port: int, username: str,
         password: str, message: str,
         bio: str = None):
    '''
    sends message to the server
    '''
    value = False
    try:
        x = start_client(server, port)
        write_user_pwd(x, username, password)
        y = read_content(x)
        z = ds_protocol.extract_json(y)
        if z.zoo == "ok":
            write_content(x, message, bio, z.foo)
            c = read_content(x)
            d = ds_protocol.extract_json(c)
            if d.zoo == "ok":
                value = True
            else:
                value = False
        else:
            value = False
        return value
    except Exception as e:
        return value


def write_content(x, message, bio, token):
    '''
    used to write message and bio to the server
    '''
    if message and message.isspace() is False:
        write_message(x, message, token)
    else:
        pass
    if bio and bio.isspace() is False:
        write_bio(x, bio, token)
    else:
        pass


def send_message(x, message, token, rec):
    '''
    sends direct message to the server
    '''
    if message:
        j = ds_protocol.create_direct_mes(message, token, rec)
        y = x.send
        y.write(j + "\r\n")
        y.flush()
    else:
        pass


def read_new(x, message, token, rec):
    '''
    sends direct new messages from the server
    '''
    if message:
        j = ds_protocol.create_direct_mes(message, token, rec)
        y = x.send
        y.write(j + "\r\n")
        y.flush()
    else:
        pass


def req_n(x, token):
    '''
    retrieves new messages from the server
    '''
    j = ds_protocol.create_req_new(token)
    y = x.send
    y.write(j + "\r\n")
    y.flush()


def req_all(x, token):
    '''
    retrieves all messages from the server
    '''
    j = ds_protocol.create_req_all(token)
    y = x.send
    y.write(j + "\r\n")
    y.flush()


def write_user_pwd(x, username, password):
    '''
    used to send message to the server to connect to
    it
    '''
    if (username and password):
        j = ds_protocol.create_json_up(username, password)
        y = x.send
        y.write(j + "\r\n")
        y.flush()
    else:
        pass


def write_message(x, message, token):
    '''
    used to send message to the server to write
    a post
    '''
    j = ds_protocol.create_json_m(message, token)
    y = x.send
    y.write(j + "\r\n")
    y.flush()


def write_bio(x, bio, token):
    '''
    used to send message to the server to write a
    bio
    '''
    j = ds_protocol.create_json_b(bio, token)
    y = x.send
    y.write(j + "\r\n")
    y.flush()


def read_content(x):
    '''
    used to read message receieved from
    the server
    '''
    y = x.recv
    msg = y.readline()[:-1]
    return msg
