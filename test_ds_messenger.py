# Vatsa Gupta
# vatsag@uci.edu
# 88321416

'''
This module tests the ds_messenger module
'''


import unittest
import ds_messenger


class testmessenger(unittest.TestCase):
    '''
    This class tests the functions in ds_messenger module
    '''
    def test_send(self):
        '''
        This function tests the send functions
        '''
        d = ds_messenger.DirectMessenger("168.235.86.101", "VatsaG", "h19")
        L = d.send("YOOOO", "VatsaG")
        assert L is True

    def test_req_new(self):
        '''
        This function tests the request new functions
        '''
        d = ds_messenger.DirectMessenger("168.235.86.101", "VatsaG", "h19")
        d.send("YOOOO", "VatsaG")
        rec = d.retrieve_new()
        ob = ds_messenger.DirectMessage()
        ob.recipient = "VatsaG"
        ob.message = "YOOOO"
        for i in rec:
            assert ob.recipient == i.recipient
            assert ob.message == i.message

    def test_req_all(self):
        '''
        This function tests the request all functions
        '''
        d = ds_messenger.DirectMessenger("168.235.86.101", "testreq", "test")
        d.send("YOOOO", "testreq")
        rec = d.retrieve_all()
        ob = ds_messenger.DirectMessage()
        ob.recipient = "testreq"
        ob.message = "YOOOO"
        for i in rec:
            assert ob.recipient == i.recipient
            assert ob.message == i.message


if __name__ == "__main__":
    unittest.main()
