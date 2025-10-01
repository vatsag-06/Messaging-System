# Vatsa Gupta
# vatsag@uci.edu
# 88321416


'''
This module creates a DirectMessenger
class that stores the sender, recipient, server,
and message information along with username and
password for the user to login. They can
send/receive messages from each other.
'''


import json
import ds_protocol
import ds_client


class DirectMessage:
    '''
    Created a DirectMessage class that
    stores recipient, message, and
    time of message
    '''
    def __init__(self):
        '''
        Initializes the attributes
        '''
        self.recipient = None
        self.message = None
        self.timestamp = None


class DirectMessenger:
    '''
    Created a DirectMessenger class that
    stores token, server, username, and
    password.
    '''
    def __init__(self, dsuserver=None, username=None, password=None):
        '''
        Initializes the attributes
        '''
        self.token = None
        self.dsuserver = dsuserver
        self.username = username
        self.password = password
        global x
        x = ds_client.start_client(self.dsuserver, 3021)
        ds_client.write_user_pwd(x, self.username, self.password)
        y = ds_client.read_content(x)
        global z
        z = ds_protocol.extract_json(y)

    def send(self, message: str, recipient: str) -> bool:
        '''
        sends the message to the recipient listed in the
        function
        '''
        try:
            ob = DirectMessage()
            ob.recipient = recipient
            ob.message = message
            ds_client.send_message(x, message, z.foo, ob.recipient)
            recv = ds_client.read_content(x)
            ext = ds_protocol.extract_json(recv)
            if ext.zoo == "ok":
                return True
            return False
        except Exception as e:
            pass

    def retrieve_new(self) -> list:
        '''
        retrieves new messages from the server
        '''
        message = []
        x = ds_client.start_client(self.dsuserver, 3021)
        ds_client.req_n(x, z.foo)
        receive = ds_client.read_content(x)
        d = json.loads(receive)
        data = d["response"]["messages"]
        for i in range(len(data)):
            obj = DirectMessage()
            obj.recipient = data[i]["from"]
            obj.message = data[i]["message"]
            obj.timestamp = data[i]["timestamp"]
            message.append(obj)
        return message

    def retrieve_all(self) -> list:
        '''
        retrieves all messages from the server
        '''
        message = []
        x = ds_client.start_client(self.dsuserver, 3021)
        ds_client.req_all(x, z.foo)
        receive = ds_client.read_content(x)
        d = json.loads(receive)
        data = d["response"]["messages"]
        for i in range(len(data)):
            obj = DirectMessage()
            obj.recipient = data[i]["from"]
            obj.message = data[i]["message"]
            obj.timestamp = data[i]["timestamp"]
            message.append(obj)
        return message
