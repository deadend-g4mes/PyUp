from .pyup import PyUp
from .__main__ import *

class Shop(PyUp):

    def __init__(self, pyup:PyUp):
        '''
        Create shop API methods using an existing LifeUp connection.

        :param PyUp pyup: Configured PyUp connection containing the LifeUp host and port.
        '''
        super().__init__(pyup.host, pyup.port)
        self.host = pyup.host
        self.port = pyup.port

    def add_item(self, name: str, desc: str = None, icon: str = None, price: int = None, action_text: str = None, disable_purchase: bool = None, stock_number: int = None, category: int = None, order: int = None, own_number: int = None, unlist: bool = None) -> Response:
        '''
        Adds a new item to the shop.

        :param str name: Name of the shop item.
        :param (optional) str desc: Description of the item.
        :param (optional) str icon: Icon identifier or image for the item.
        :param (optional) int price: Purchase price in coins (from 1 to 999999).
        :param (optional) str action_text: Custom text for the item's action button.
        :param (optional) bool disable_purchase: Whether purchasing the item is disabled.
        :param (optional) int stock_number: Available stock; -1 represents unlimited stock.
        :param (optional) int category: ID of the shop category.
        :param (optional) int order: Display order of the item.
        :param (optional) int own_number: Initial quantity owned by the user.
        :param (optional) bool unlist: Whether the item should be hidden from the shop listing.
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
        if price is not None and (price < 1 or price > 999999):
            raise ValueError("param: price: must have a value less than 999999 and greater than or equal to 1")
        elif stock_number is not None and (stock_number < -1 or stock_number > 999999):
            raise ValueError("param: stock_number: must have a value less than 999999 and greater than or equal to -1")
        elif category is not None and category < 0:
                raise ValueError("param: category: must have a value greater than or equal to 0")
                
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        url = 'url=lifeup://api/add_item?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)

        return result

    def edit_item(self, id: int = None, name: str = None, set_name: str = None, set_desc: str = None, set_icon: str = None, set_price: int = None, set_price_type: CountSetType = None, action_text: str = None, disable_purchase: bool = None, disable_use: bool = None, stock_number: int = None, stock_number_type: CountSetType = None, title_color_string: str = None, category_id: int = None, order: int = None, own_number: int = None, own_number_type: CountSetType = None, unlist: bool = None) -> Response:
        '''
        Edits the specified item in the shop.

        :param (optional) int id: ID of the item to edit; provide this or name.
        :param (optional) str name: Current name of the item to edit; provide this or id.
        :param (optional) str set_name: New item name.
        :param (optional) str set_desc: New item description.
        :param (optional) str set_icon: New item icon identifier or image.
        :param (optional) int set_price: New item price (from 1 to 999999).
        :param (optional) CountSetType set_price_type: Set price absolutely or relative to its current value.
        :param (optional) str action_text: New text for the item's action button.
        :param (optional) bool disable_purchase: Whether purchasing the item is disabled.
        :param (optional) bool disable_use: Whether using the item is disabled.
        :param (optional) int stock_number: New available stock; -1 represents unlimited stock.
        :param (optional) CountSetType stock_number_type: Set stock absolutely or relative to its current value.
        :param (optional) str title_color_string: Item title color as a hexadecimal color string.
        :param (optional) int category_id: ID of the category to assign the item to.
        :param (optional) int order: New display order of the item.
        :param (optional) int own_number: New quantity owned by the user.
        :param (optional) CountSetType own_number_type: Set owned quantity absolutely or relatively.
        :param (optional) bool unlist: Whether the item should be hidden from the shop listing.
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
        if set_price is not None and (set_price < 1 or set_price > 999999):
            raise ValueError("param: price: must have a value less than 999999 and greater than or equal to 1")
        elif stock_number is not None and (stock_number < -1 or stock_number > 999999):
            raise ValueError("param: stock_number: must have a value less than 999999 and greater than or equal to -1")
        elif category_id is not None and category_id < 0:
                raise ValueError("param: category: must have a value greater than or equal to 0")
        elif title_color_string is not None and not color_check(title_color_string):
            raise ValueError("param: title_color_string: must be a valid hex color code.")
                
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        url = 'url=lifeup://api/item?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)

        return result

    def edit_loot_box(self, id: int = None, name: str = None, sub_id: int = None, sub_name: str = None, set_type: CountSetType = None, amount: int = None, probability: int = None, fixed: bool = None) -> Response:
        '''
        Modify the loot box effect of the specified box item, support adjustment of probability, number of rewards and increase content.

        :param (optional) int id: ID of the loot-box item; provide this or name.
        :param (optional) str name: Name of the loot-box item; provide this or id.
        :param (optional) int sub_id: ID of the reward entry in the loot box; provide this or sub_name.
        :param (optional) str sub_name: Name of the reward entry in the loot box; provide this or sub_id.
        :param (optional) CountSetType set_type: Whether amount is set absolutely or relatively.
        :param (optional) int amount: Quantity of the reward entry.
        :param (optional) int probability: Probability assigned to the reward entry.
        :param (optional) bool fixed: Whether the reward entry is fixed in the loot box.
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
                
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        if id is None and name is None:
            raise ValueError("param: id || name: must have a value.")
        if sub_id is None and sub_name is None:
            raise ValueError("param: sub_id || sub_name: must have a value.")
        if id is not None and id < 1:
            raise ValueError("param: id: must have a value greater than 0")
        if sub_id is not None and sub_id < 1:
            raise ValueError("param: sub_id: must have a value greater than 0")

        url = 'url=lifeup://api/loot_box?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)

        return result

    def use_item(self, id: int = None, name: str = None, use_times: int = None) -> Response:
        '''
        Use a shop item one or more times.

        :param (optional) int id: ID of the item to use; provide this or name.
        :param (optional) str name: Name of the item to use; provide this or id.
        :param (optional) int use_times: Number of times to use the item (must be greater than 0).
        :return: :class:`Response <Response>` object
        :rtype: requests.Response
        '''
                
        params = vars()
        try:
            params.pop('self')
        finally:
            pass

        if id is None and name is None:
            raise ValueError("param: id || name: must have a value.")
        if id is not None and id < 1:
            raise ValueError("param: id: must have a value greater than 0")
        if use_times is not None and use_times < 1:
            raise ValueError("param: use_times: must have a value greater than 0")

        url = 'url=lifeup://api/use_item?'
        for key, value in params.items():
            if value is not None:
                url = url + key + '=' + str(value) + '%26'
            else:
                continue
        url = url[:-3]

        result = call(call=url,host=self.host,port=self.port)

        return result
