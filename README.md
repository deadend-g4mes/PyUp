# PyUp

A Python library for interacting with the LifeUp API.

## Installation

```shell
pip install PyUp-LifeUp-API
```

## Setup

Create a `PyUp` connection with the host and port configured in LifeUp, then
pass it to the API class you want to use. The examples below assume this setup:

```python
from pyup import ATM, General, Pomodoro, PyUp, Shop, Task

pyup = PyUp(host="host_ip", port="port")
general = General(pyup)
tasks = Task(pyup)
shop = Shop(pyup)
atm = ATM(pyup)
pomodoro = Pomodoro(pyup)
```

Methods return a `requests.Response`. Optional parameters default to `None`
unless another default is shown. Parameters described as alternatives mean
provide at least one of those values.

## Running tests

Run the unit tests from the project root:

```shell
python -m unittest discover -s tests -v
```

## General

### `General.toast(text, type=0, isLong=False)`

Show a styled popup message.

```python
response = general.toast(text="Task complete!", type=1, isLong=True)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `text` (`str`) | Yes | Message to display. |
| `type` (`int`) | No | Popup style from `0` to `6`; defaults to `0`. |
| `isLong` (`bool`) | No | Whether the popup uses the longer display duration; defaults to `False`. |

### `General.reward(content, type, number, skills=None, item_id=None, item_name=None, silent=None)`

Give the user a coin, experience, or item reward.

```python
response = general.reward(content="Daily goal", type="coin", number=10)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `content` (`str`) | Yes | Text shown with the reward. |
| `type` (`str`) | Yes | Reward type: `"coin"`, `"exp"`, or `"item"`. |
| `number` (`int`) | Yes | Amount of the reward. |
| `skills` (`list`) | No | Skill IDs to associate with an experience reward. |
| `item_id` (`int`) | No | ID of the item to grant. |
| `item_name` (`str`) | No | Name of the item to grant. |
| `silent` (`bool`) | No | Whether to suppress the UI notification. |

### `General.penality(content, type, number, skills=None, item_id=None, item_name=None, silent=None)`

Apply a coin, experience, or item penalty. The method is spelled `penality`
in the current Python API.

```python
response = general.penality(content="Missed deadline", type="coin", number=5)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `content` (`str`) | Yes | Text shown with the penalty. |
| `type` (`str`) | Yes | Penalty type: `"coin"`, `"exp"`, or `"item"`. |
| `number` (`int`) | Yes | Amount of the penalty. |
| `skills` (`list`) | No | Skill IDs to associate with an experience penalty. |
| `item_id` (`int`) | No | ID of the item to remove. |
| `item_name` (`str`) | No | Name of the item to remove. |
| `silent` (`bool`) | No | Whether to suppress the UI notification. |

## Tasks

### `Task.add_task(todo, ...)`

Create a task. Optional values are omitted from the LifeUp request when not
provided.

```python
response = tasks.add_task(
    todo="Read for 20 minutes",
    notes="Before bed",
    coin=10,
    exp=5,
)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `todo` (`str`) | Yes | Task title. |
| `notes` (`str`) | No | Additional task notes. |
| `coin` (`int`) | No | Fixed coin reward for completing the task. |
| `coin_var` (`int`) | No | Variable coin reward amount. |
| `exp` (`int`) | No | Experience reward for completing the task. |
| `skills` (`list`) | No | Skill IDs associated with the experience reward. |
| `category` (`int`) | No | Task category ID. |
| `frequency` (`int`) | No | Repeat frequency for a repeating task. |
| `importance` (`int`) | No | LifeUp importance rating. |
| `difficulty` (`int`) | No | LifeUp difficulty rating. |
| `item_id` (`int`) | No | ID of the item granted as a reward. |
| `item_name` (`str`) | No | Name of the item granted as a reward. |
| `item_amount` (`int`) | No | Quantity of the reward item. |
| `deadline` (`int`) | No | Deadline timestamp used by LifeUp. |
| `color` (`str`) | No | Task color as a hexadecimal color string. |
| `background_url` (`str`) | No | URL of the task background image. |
| `frozen` (`bool`) | No | Whether the task starts frozen. |
| `freeze_until` (`int`) | No | Timestamp until which the task is frozen. |
| `coin_penality_factor` (`float`) | No | Coin penalty factor for the task. |
| `exp_pentalty_factor` (`float`) | No | Experience penalty factor for the task. |
| `write_feelings` (`bool`) | No | Whether to prompt for feelings when completing the task. |

### `Task.complete_task(id=None, gid=None, name=None, ...)`

Complete an unfinished task, optionally setting its completion count and
reward behavior.

```python
response = tasks.complete_task(name="Read for 20 minutes", reward_factor=1.5)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `id` (`int`) | One of `id`, `gid`, or `name` | Local task ID. |
| `gid` (`int`) | One of `id`, `gid`, or `name` | Global task ID. |
| `name` (`str`) | One of `id`, `gid`, or `name` | Task name. |
| `ui` (`bool`) | No | Whether LifeUp shows the completion UI. |
| `count` (`int`) | No | Number of repetitions to complete. |
| `count_set_type` (`CountSetType`) | No | Whether `count` is absolute or relative. |
| `count_force_sum_up` (`bool`) | No | Whether to force the repetition count to sum up. |
| `reward_factor` (`float`) | No | Multiplier applied to the task reward. |

### `Task.give_up_task(id=None, gid=None, name=None)`

Give up a task.

```python
response = tasks.give_up_task(name="Read for 20 minutes")
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `id` (`int`) | One of `id`, `gid`, or `name` | Local task ID. |
| `gid` (`int`) | One of `id`, `gid`, or `name` | Global task ID. |
| `name` (`str`) | One of `id`, `gid`, or `name` | Task name. |

### `Task.freeze_task(id=None, gid=None, name=None)`

Freeze a repeating task.

```python
response = tasks.freeze_task(name="Weekly review")
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `id` (`int`) | One of `id`, `gid`, or `name` | Local task ID. |
| `gid` (`int`) | One of `id`, `gid`, or `name` | Global task ID. |
| `name` (`str`) | One of `id`, `gid`, or `name` | Task name. |

### `Task.unfreeze_task(id=None, gid=None, name=None)`

Unfreeze a repeating task.

```python
response = tasks.unfreeze_task(name="Weekly review")
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `id` (`int`) | One of `id`, `gid`, or `name` | Local task ID. |
| `gid` (`int`) | One of `id`, `gid`, or `name` | Global task ID. |
| `name` (`str`) | One of `id`, `gid`, or `name` | Task name. |

### `Task.delete_task(id=None, gid=None, name=None)`

Delete a task.

```python
response = tasks.delete_task(name="Old task")
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `id` (`int`) | One of `id`, `gid`, or `name` | Local task ID. |
| `gid` (`int`) | One of `id`, `gid`, or `name` | Global task ID. |
| `name` (`str`) | One of `id`, `gid`, or `name` | Task name. |

## Shop

### `Shop.add_item(name, ...)`

Add an item to the shop.

```python
response = shop.add_item(name="Coffee", desc="A small treat", price=20)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `name` (`str`) | Yes | Item name. |
| `desc` (`str`) | No | Item description. |
| `icon` (`str`) | No | Item icon identifier or image. |
| `price` (`int`) | No | Purchase price in coins, from `1` to `999999`. |
| `action_text` (`str`) | No | Custom text for the item's action button. |
| `disable_purchase` (`bool`) | No | Whether purchasing the item is disabled. |
| `stock_number` (`int`) | No | Available stock; `-1` represents unlimited stock. |
| `category` (`int`) | No | Shop category ID. |
| `order` (`int`) | No | Item display order. |
| `own_number` (`int`) | No | Initial quantity owned by the user. |
| `unlist` (`bool`) | No | Whether the item is hidden from the shop listing. |

### `Shop.edit_item(id=None, name=None, ...)`

Edit an existing shop item.

```python
response = shop.edit_item(name="Coffee", set_price=25, set_desc="Updated treat")
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `id` (`int`) | One of `id` or `name` | ID of the item to edit. |
| `name` (`str`) | One of `id` or `name` | Current item name. |
| `set_name` (`str`) | No | New item name. |
| `set_desc` (`str`) | No | New item description. |
| `set_icon` (`str`) | No | New item icon identifier or image. |
| `set_price` (`int`) | No | New price, from `1` to `999999`. |
| `set_price_type` (`CountSetType`) | No | Whether to set the price absolutely or relative to its current value. |
| `action_text` (`str`) | No | New text for the item's action button. |
| `disable_purchase` (`bool`) | No | Whether purchasing the item is disabled. |
| `disable_use` (`bool`) | No | Whether using the item is disabled. |
| `stock_number` (`int`) | No | New available stock; `-1` represents unlimited stock. |
| `stock_number_type` (`CountSetType`) | No | Whether to set stock absolutely or relative to its current value. |
| `title_color_string` (`str`) | No | Item title color as a hexadecimal color string. |
| `category_id` (`int`) | No | ID of the category to assign the item to. |
| `order` (`int`) | No | New item display order. |
| `own_number` (`int`) | No | New quantity owned by the user. |
| `own_number_type` (`CountSetType`) | No | Whether to set owned quantity absolutely or relatively. |
| `unlist` (`bool`) | No | Whether the item is hidden from the shop listing. |

`CountSetType` is defined in `pyup.__main__`; its members are `ABSOLUTE` and
`RELATIVE`.

### `Shop.edit_loot_box(id=None, name=None, sub_id=None, sub_name=None, ...)`

Change a reward entry in a loot-box item.

```python
response = shop.edit_loot_box(
    name="Mystery Box",
    sub_name="Potion",
    amount=2,
    probability=50,
)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `id` (`int`) | One of `id` or `name` | ID of the loot-box item. |
| `name` (`str`) | One of `id` or `name` | Name of the loot-box item. |
| `sub_id` (`int`) | One of `sub_id` or `sub_name` | ID of a reward entry in the loot box. |
| `sub_name` (`str`) | One of `sub_id` or `sub_name` | Name of a reward entry in the loot box. |
| `set_type` (`CountSetType`) | No | Whether `amount` is set absolutely or relatively. |
| `amount` (`int`) | No | Quantity of the reward entry. |
| `probability` (`int`) | No | Probability assigned to the reward entry. |
| `fixed` (`bool`) | No | Whether the reward entry is fixed in the loot box. |

### `Shop.use_item(id=None, name=None, use_times=None)`

Use an item from the shop inventory.

```python
response = shop.use_item(name="Coffee", use_times=1)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `id` (`int`) | One of `id` or `name` | ID of the item to use. |
| `name` (`str`) | One of `id` or `name` | Name of the item to use. |
| `use_times` (`int`) | No | Number of times to use the item; if provided, must be greater than `0`. |

## ATM

### `ATM.deposit(amount)`

Deposit coins into the LifeUp bank.

```python
response = atm.deposit(amount=50)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `amount` (`int`) | Yes | Number of coins to deposit; must be greater than `0`. |

### `ATM.withdraw(amount)`

Withdraw coins from the LifeUp bank.

```python
response = atm.withdraw(amount=20)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `amount` (`int`) | Yes | Number of coins to withdraw; must be greater than `0`. |

## Pomodoro

### `Pomodoro.add_record(start_time=None, duration=None, end_time=None, ...)`

Add a Pomodoro record and associate it with a task. Provide at least one of
`duration`, `start_time`, or `end_time`; the duration must be at least 30
seconds.

```python
from datetime import datetime

response = pomodoro.add_record(
    start_time=datetime.now().astimezone(),
    duration=1500,
    task_name="Read for 20 minutes",
)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `start_time` (`datetime`) | No | Session start time. |
| `duration` (`int`) | One of `start_time`, `duration`, or `end_time` | Session duration in seconds; must be at least `30`. |
| `end_time` (`datetime`) | No | Session end time. |
| `reward_tomatoes` (`bool`) | No | Whether to grant the Pomodoro tomato reward. |
| `task_id` (`int`) | One of `task_id`, `task_gid`, or `task_name` | Local ID of the associated task. |
| `task_gid` (`int`) | One of `task_id`, `task_gid`, or `task_name` | Global ID of the associated task. |
| `task_name` (`str`) | One of `task_id`, `task_gid`, or `task_name` | Name of the associated task. |

### `Pomodoro.edit_pomodoro(edit_item_id, ...)`

Edit a Pomodoro record. If the record is not found, the API may create a new
one.

```python
response = pomodoro.edit_pomodoro(
    edit_item_id=123,
    duration=1500,
    task_name="Read for 20 minutes",
    ui=True,
)
```

| Parameter | Required | Explanation |
| --- | --- | --- |
| `edit_item_id` (`int`) | Yes | ID of the Pomodoro record to edit. |
| `start_time` (`datetime`) | No | Session start time. |
| `duration` (`int`) | One of `start_time`, `duration`, or `end_time` | Session duration in seconds; must be at least `30`. |
| `end_time` (`datetime`) | No | Session end time. |
| `reward_tomatoes` (`bool`) | No | Whether to grant the Pomodoro tomato reward. |
| `task_id` (`int`) | One of `task_id`, `task_gid`, or `task_name` | Local ID of the associated task. |
| `task_gid` (`int`) | One of `task_id`, `task_gid`, or `task_name` | Global ID of the associated task. |
| `task_name` (`str`) | One of `task_id`, `task_gid`, or `task_name` | Name of the associated task. |
| `ui` (`bool`) | No | Whether LifeUp shows the edit UI. |

For more details about the LifeUp API behavior, see the
[LifeUp API documentation](https://docs.lifeupapp.fun/en/#/guide/api).
