from .pyup import PyUp
from .__main__ import *

class ATM(PyUp):

    def __init__(self, pyup:PyUp):
        '''
        Create ATM API methods using an existing LifeUp connection.

        :param PyUp pyup: Configured PyUp connection containing the LifeUp host and port.
        '''
        super().__init__(pyup.host, pyup.port)
        self.host = pyup.host
        self.port = pyup.port

    def deposit(self, amount: int):
        '''
        Deposit coins into the LifeUp bank.

        :param int amount: Number of coins to deposit (must be greater than 0).
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''

        params = vars()
        try:
            params.pop('self')
        finally:
            pass
        
        if amount < 1:
            raise ValueError('param: amount: value must be greater than 0')
        
        url = 'url=lifeup://api/deposit?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)

        return result
    
    def withdraw(self, amount: int):
        '''
        Withdraw coins from the LifeUp bank.

        :param int amount: Number of coins to withdraw (must be greater than 0).
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''

        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        if amount < 1:
            raise ValueError('param: amount: value must be greater than 0')

        url = 'url=lifeup://api/withdraw?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)

        return result