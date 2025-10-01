# Vatsa Gupta
# vatsag@uci.edu
# 88321416

'''
This module tests the part 1 of the code
'''

import json
import unittest
import ds_client
import ds_protocol


class testmessengerprotocol(unittest.TestCase):
    '''
    This class tests the functions in part 1 of module
    '''
    def test_send_message(self):
        '''
        This function tests whether a direct message is being sent to
        a person
        '''
        x = ds_client.start_client("168.235.86.101", 3021)
        ds_client.write_user_pwd(x, "VatsaG", "h19")
        y = ds_client.read_content(x)
        global z
        z = ds_protocol.extract_json(y)
        ds_client.send_message(x, "Hii", z.foo, "VatsaG")
        rec = ds_client.read_content(x)
        assert (rec ==
                '{"response": {"type": "ok", "message": "Direct message sent"}}'
                )

    def test_req_new(self):
        '''
        This function tests whether a new message is being retrieved from
        a person
        '''
        x = ds_client.start_client("168.235.86.101", 3021)
        ds_client.write_user_pwd(x, "VatsaG", "h19")
        y = ds_client.read_content(x)
        global z
        z = ds_protocol.extract_json(y)
        ds_client.send_message(x, "Hii", z.foo, "VatsaG")
        ds_client.req_n(x, z.foo)
        rec = ds_client.read_content(x)
        recs = ds_client.read_content(x)
        d = json.loads(recs)
        assert json.loads(recs) == {"response": {"type": "ok", "messages": d['response']['messages']}}

    def test_req_all(self):
        '''
        This function tests whether all messages are being sent to
        a person
        '''
        x = ds_client.start_client("168.235.86.101", 3021)
        ds_client.write_user_pwd(x, "VatsaG", "h19")
        y = ds_client.read_content(x)
        global z
        z = ds_protocol.extract_json(y)
        ds_client.send_message(x, "Hii", z.foo, "VatsaG")
        ds_client.req_all(x, z.foo)
        rec = ds_client.read_content(x)
        recs = ds_client.read_content(x)
        d = json.loads(recs)
        assert json.loads(recs) == {"response": {"type": "ok", "messages": d['response']['messages']}}


if __name__ == "__main__":
    unittest.main()
