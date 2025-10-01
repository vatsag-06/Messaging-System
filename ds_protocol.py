# ds_protocol.py
# Vatsa Gupta
# vatsag@uci.edu
# 88321416

'''
This is a module that deals with json type.
It takes a json type and returns a string of that
type to be sent to the server
'''

import json
import time
from collections import namedtuple
from Profile import Post


DataTuple = namedtuple('DataTuple', ['foo', 'zoo'])


class JSONError(Exception):
    '''
    Raises a custom exception
    '''
    pass


def create_json_up(username, password):
    '''
    Returns json string for joining server
    '''
    try:
        msg = {"join": {"username": username,
                        "password": password,
                        "token": ""}}
        return json.dumps(msg)
    except Exception as e:
        raise JSONError() from e


def create_json_m(message, token):
    '''
    Returns json string for sending message
    '''
    try:
        msg = {"token": token, "post":
               Post(entry=message, timestamp=str(time.time()))}
        return json.dumps(msg)
    except Exception as e:
        raise JSONError() from e


def create_json_b(bio, token):
    '''
    Returns json string for sending bio
    '''
    try:
        msg = {"token": token,
               "bio":
               Post(entry=bio,
                    timestamp=str(time.time()))}
        return json.dumps(msg)
    except Exception as e:
        raise JSONError() from e


def create_direct_mes(message, token, rec):
    '''
    Returns json string for sending direct message
    to a user
    '''
    try:
        msg = {"token": token,
               "directmessage": {"entry": message, "recipient": rec,
                                 "timestamp": str(time.time())}}
        return json.dumps(msg)
    except Exception as e:
        raise JSONError() from e


def create_req_new(token):
    '''
    Returns json string for requesting new messages
    from the server
    '''
    try:
        msg = {"token": token, "directmessage": "new"}
        return json.dumps(msg)
    except Exception as e:
        raise JSONError() from e


def create_req_all(token):
    '''
    Returns json string for requesting all messages
    from the server
    '''
    try:
        msg = {"token": token, "directmessage": "all"}
        return json.dumps(msg)
    except Exception as e:
        raise JSONError() from e


def extract_json(json_msg: str) -> DataTuple:
    '''
  Call the json.loads function on a json
  string and convert it to a DataTuple object
    '''
    try:
        json_obj = json.loads(json_msg)
        if "response" in json_obj and "token" in json_obj["response"]:
            foo = json_obj["response"]["token"]
        else:
            foo = ''
        if "response" in json_obj and "type" in json_obj["response"]:
            zoo = json_obj["response"]["type"]
        else:
            zoo = ''
    except json.JSONDecodeError:
        print("Json cannot be decoded.")
    return DataTuple(foo, zoo)
