from .pyup import PyUp
from .__main__ import *

class Task(PyUp):

    def __init__(self, pyup:PyUp):
        '''
        Create task API methods using an existing LifeUp connection.

        :param PyUp pyup: Configured PyUp connection containing the LifeUp host and port.
        '''
        super().__init__(pyup.host, pyup.port)
        self.host = pyup.host
        self.port = pyup.port

    def add_task(self, todo: str, notes: str = None, coin: int = None, coin_var: int = None, exp: int = None, skills: list = None, category: int = None, frequency: int = None, importance: int = None, difficulty: int = None, item_id: int = None, item_name: str = None, item_amount: int = None, deadline: int = None, color: str = None, background_url: str = None, frozen: bool = None, freeze_until: int = None, coin_penality_factor: float = None, exp_pentalty_factor: float = None, write_feelings: bool = None) -> Response:
        '''
        Creates a task.

        :param str todo: Task title.
        :param (optional) str notes: Additional task notes.
        :param (optional) int coin: Fixed coin reward for completing the task.
        :param (optional) int coin_var: Variable coin reward amount.
        :param (optional) int exp: Experience reward for completing the task.
        :param (optional) list skills: Skill IDs associated with the experience reward.
        :param (optional) int category: ID of the task category.
        :param (optional) int frequency: Repeat frequency for a repeating task.
        :param (optional) int importance: LifeUp importance rating for the task.
        :param (optional) int difficulty: LifeUp difficulty rating for the task.
        :param (optional) int item_id: ID of the item granted as a reward.
        :param (optional) str item_name: Name of the item granted as a reward.
        :param (optional) int item_amount: Quantity of the reward item.
        :param (optional) int deadline: Deadline timestamp used by LifeUp.
        :param (optional) str color: Task color as a hexadecimal color string.
        :param (optional) str background_url: URL of the task background image.
        :param (optional) bool frozen: Whether the task should start frozen.
        :param (optional) int freeze_until: Timestamp until which the task is frozen.
        :param (optional) float coin_penality_factor: Coin penalty factor for the task.
        :param (optional) float exp_pentalty_factor: Experience penalty factor for the task.
        :param (optional) bool write_feelings: Whether to prompt for feelings when completing the task.
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
        if not color_check(color):
            raise ValueError("param: title_color_string: value must be a valid hex color code.")
        
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        url = 'url=lifeup://api/add_task?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)

        return result
        
    def complete_task(self, id: int = None, gid: int = None, name: str = None, ui: bool = None, count: int = None, count_set_type: CountSetType = None, count_force_sum_up: bool = None, reward_factor: float = None) -> Response:
        '''
        Completes a task. Only unfinished tasks will be searched.

        :param (optional) int id: Local ID of the task to complete; provide this, gid, or name.
        :param (optional) int gid: Global ID of the task to complete; provide this, id, or name.
        :param (optional) str name: Name of the task to complete; provide this, id, or gid.
        :param (optional) bool ui: Whether LifeUp should show the completion UI.
        :param (optional) int count: Number of repetitions to complete.
        :param (optional) CountSetType count_set_type: Whether count is an absolute or relative value.
        :param (optional) bool count_force_sum_up: Whether to force the repetition count to sum up.
        :param (optional) float reward_factor: Multiplier applied to the task reward.
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
        if id is None and gid is None and name is None:
            raise ValueError("OneOfType: id, gid or name must have a value.")
        
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        url = 'url=lifeup://api/complete?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)
            
        return result

    def give_up_task(self, id: int = None, gid: int = None, name: str = None) -> Response:

        '''
        Gives up a task.

        :param (optional) int id: Local ID of the task to give up; provide this, gid, or name.
        :param (optional) int gid: Global ID of the task to give up; provide this, id, or name.
        :param (optional) str name: Name of the task to give up; provide this, id, or gid.
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
        if id is None and gid is None and name is None:
            raise ValueError("OneOfType: id, gid or name must have a value.")
        
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        url = 'url=lifeup://api/give_up?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)
            
        return result

    def freeze_task(self, id: int = None, gid: int = None, name: str = None) -> Response:

        '''
        Freezes a task, only for repeating tasks.

        :param (optional) int id: Local ID of the repeating task to freeze; provide this, gid, or name.
        :param (optional) int gid: Global ID of the repeating task to freeze; provide this, id, or name.
        :param (optional) str name: Name of the repeating task to freeze; provide this, id, or gid.
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
        if id is None and gid is None and name is None:
            raise ValueError("OneOfType: id, gid or name must have a value.")
        
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        url = 'url=lifeup://api/freeze?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)
            
        return result
            
    def unfreeze_task(self, id: int = None, gid: int = None, name: str = None) -> Response:

        '''
        Unfreezes a task, only for repeating tasks.

        :param (optional) int id: Local ID of the repeating task to unfreeze; provide this, gid, or name.
        :param (optional) int gid: Global ID of the repeating task to unfreeze; provide this, id, or name.
        :param (optional) str name: Name of the repeating task to unfreeze; provide this, id, or gid.
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
        if id is None and gid is None and name is None:
            raise ValueError("OneOfType: id, gid or name must have a value.")
        
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        url = 'url=lifeup://api/unfreeze?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)
            
        return result

    def delete_task(self, id: int = None, gid: int = None, name: str = None) -> Response:

        '''
        Deletes a task.

        :param (optional) int id: Local ID of the task to delete; provide this, gid, or name.
        :param (optional) int gid: Global ID of the task to delete; provide this, id, or name.
        :param (optional) str name: Name of the task to delete; provide this, id, or gid.
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
        if id is None and gid is None and name is None:
            raise ValueError("OneOfType: id, gid or name must have a value.")
        
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        url = 'url=lifeup://api/delete_task?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)
            
        return result
