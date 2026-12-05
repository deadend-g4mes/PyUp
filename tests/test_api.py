import unittest
from datetime import datetime, timezone
from unittest.mock import patch

from pyup import ATM, General, Pomodoro, PyUp, Shop, Task
from pyup.__main__ import call, color_check, time_to_epoch


class HelperTests(unittest.TestCase):
    def test_call_builds_lifeup_http_url(self):
        with patch("pyup.__main__.http.get") as get:
            response = call("url=lifeup://api/toast?text=hello", "localhost", "8080")

        self.assertIs(response, get.return_value)
        get.assert_called_once_with(
            url="http://localhost:8080/api?url=lifeup://api/toast?text=hello"
        )

    def test_color_check_accepts_optional_and_hex_colors(self):
        self.assertTrue(color_check(None))
        self.assertTrue(color_check("#abc"))
        self.assertTrue(color_check("#A1b2C3"))
        self.assertFalse(color_check("blue"))

    def test_time_to_epoch_returns_milliseconds(self):
        value = datetime(1970, 1, 1, tzinfo=timezone.utc)

        self.assertEqual(time_to_epoch(value), 0)


class ApiTests(unittest.TestCase):
    host = "localhost"
    port = "8080"

    def setUp(self):
        self.connection = PyUp(self.host, self.port)
        self.response = object()

    def assert_endpoint(self, mock_call, endpoint, query):
        mock_call.assert_called_once_with(
            call=f"url=lifeup://api/{endpoint}?{query}",
            host=self.host,
            port=self.port,
        )

    def test_connection_is_shared_with_api_classes(self):
        for api_type in (ATM, General, Pomodoro, Shop, Task):
            with self.subTest(api_type=api_type.__name__):
                api = api_type(self.connection)
                self.assertEqual((api.host, api.port), (self.host, self.port))

    def test_atm_deposit_and_withdraw(self):
        atm = ATM(self.connection)

        with patch("pyup.atm.call", return_value=self.response) as mock_call:
            self.assertIs(atm.deposit(25), self.response)
        self.assert_endpoint(mock_call, "deposit", "amount=25")

        with patch("pyup.atm.call", return_value=self.response) as mock_call:
            self.assertIs(atm.withdraw(10), self.response)
        self.assert_endpoint(mock_call, "withdraw", "amount=10")

    def test_atm_rejects_non_positive_amount(self):
        atm = ATM(self.connection)

        with patch("pyup.atm.call") as mock_call:
            for amount in (0, -1):
                with self.subTest(amount=amount):
                    with self.assertRaises(ValueError):
                        atm.deposit(amount)
                    with self.assertRaises(ValueError):
                        atm.withdraw(amount)

        mock_call.assert_not_called()

    def test_general_toast_and_reward(self):
        general = General(self.connection)

        with patch("pyup.general.call", return_value=self.response) as mock_call:
            self.assertIs(general.toast("hello", type=2), self.response)
        self.assert_endpoint(mock_call, "toast", "text=hello%26type=2%26isLong=False")

        with patch("pyup.general.call", return_value=self.response) as mock_call:
            self.assertIs(
                general.reward(content="Goal", type="coin", number=10),
                self.response,
            )
        self.assert_endpoint(mock_call, "reward", "content=Goal%26type=coin%26number=10")

    def test_general_rejects_invalid_reward_type(self):
        general = General(self.connection)

        with patch("pyup.general.call") as mock_call:
            with self.assertRaises(ValueError):
                general.reward(content="Goal", type="unknown", number=1)

        mock_call.assert_not_called()

    def test_general_penalty_uses_connection(self):
        general = General(self.connection)

        with patch("pyup.general.call", return_value=self.response) as mock_call:
            self.assertIs(
                general.penality(content="Missed goal", type="coin", number=3),
                self.response,
            )

        self.assert_endpoint(
            mock_call,
            "penality",
            "content=Missed goal%26type=coin%26number=3",
        )

    def test_add_task_serializes_parameters_and_checks_color(self):
        task = Task(self.connection)

        with patch("pyup.task.call", return_value=self.response) as mock_call:
            self.assertIs(
                task.add_task(todo="Read", coin=5),
                self.response,
            )
        self.assert_endpoint(mock_call, "add_task", "todo=Read%26coin=5")

        with patch("pyup.task.call") as mock_call:
            with self.assertRaises(ValueError):
                task.add_task(todo="Read", color="blue")
        mock_call.assert_not_called()

    def test_task_actions_accept_identifier_and_require_one(self):
        task = Task(self.connection)
        actions = {
            "complete_task": ("complete", "id=42"),
            "give_up_task": ("give_up", "name=Read"),
            "freeze_task": ("freeze", "name=Weekly"),
            "unfreeze_task": ("unfreeze", "name=Weekly"),
            "delete_task": ("delete_task", "name=Old task"),
        }

        for method_name, (endpoint, query) in actions.items():
            with self.subTest(method=method_name):
                with patch("pyup.task.call", return_value=self.response) as mock_call:
                    method = getattr(task, method_name)
                    identifier = {"id": 42} if query == "id=42" else {
                        "name": query.split("=", 1)[1]
                    }
                    self.assertIs(method(**identifier), self.response)
                self.assert_endpoint(mock_call, endpoint, query)

        with self.assertRaises(ValueError):
            task.complete_task()

    def test_add_shop_item_with_optional_values_omitted(self):
        shop = Shop(self.connection)

        with patch("pyup.shop.call", return_value=self.response) as mock_call:
            self.assertIs(shop.add_item(name="Coffee"), self.response)

        self.assert_endpoint(mock_call, "add_item", "name=Coffee")

    def test_shop_validates_item_fields_and_updates(self):
        shop = Shop(self.connection)

        with patch("pyup.shop.call") as mock_call:
            with self.assertRaises(ValueError):
                shop.add_item(name="Coffee", price=0)
        mock_call.assert_not_called()

        with patch("pyup.shop.call", return_value=self.response) as mock_call:
            self.assertIs(
                shop.edit_item(name="Coffee", set_price=25),
                self.response,
            )
        self.assert_endpoint(mock_call, "item", "name=Coffee%26set_price=25")

    def test_shop_loot_box_and_use_item_accept_identifiers(self):
        shop = Shop(self.connection)

        with patch("pyup.shop.call", return_value=self.response) as mock_call:
            self.assertIs(
                shop.edit_loot_box(id=1, sub_id=2, amount=3),
                self.response,
            )
        self.assert_endpoint(
            mock_call,
            "loot_box",
            "id=1%26sub_id=2%26amount=3",
        )

        with patch("pyup.shop.call", return_value=self.response) as mock_call:
            self.assertIs(shop.use_item(id=2, use_times=1), self.response)
        self.assert_endpoint(mock_call, "use_item", "id=2%26use_times=1")

        with self.assertRaises(ValueError):
            shop.use_item()
        with self.assertRaises(ValueError):
            shop.edit_loot_box(name="Box")

    def test_pomodoro_records_convert_duration_to_milliseconds(self):
        pomodoro = Pomodoro(self.connection)

        with patch("pyup.pomodoro.call", return_value=self.response) as mock_call:
            self.assertIs(
                pomodoro.add_record(duration=30, task_id=5),
                self.response,
            )
        self.assert_endpoint(
            mock_call,
            "add_pomodoro",
            "duration=30000%26task_id=5",
        )

        with patch("pyup.pomodoro.call", return_value=self.response) as mock_call:
            self.assertIs(
                pomodoro.edit_pomodoro(7, duration=60, task_name="Read"),
                self.response,
            )
        self.assert_endpoint(
            mock_call,
            "edit_pomodoro",
            "edit_item_id=7%26duration=60000%26task_name=Read",
        )

    def test_pomodoro_validates_duration_and_task_identifier(self):
        pomodoro = Pomodoro(self.connection)

        with self.assertRaises(ValueError):
            pomodoro.add_record(duration=29, task_name="Read")
        with self.assertRaises(ValueError):
            pomodoro.add_record(duration=30)


if __name__ == "__main__":
    unittest.main()
