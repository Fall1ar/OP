import importlib.util
import sys
import unittest
from pathlib import Path
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock, patch


class _Battery:
    def __init__(self, percentages):
        self._percentages = iter(percentages)

    def battery_percent(self):
        return next(self._percentages)


class _Display:
    def __init__(self):
        self.numbers = []

    def number(self, value):
        self.numbers.append(value)


class _Buttons:
    def __init__(self, pressed):
        self._states = iter(pressed)

    def pressed(self):
        return next(self._states, set())


class _Button:
    LEFT = "left"
    RIGHT = "right"


class BatteryTestTests(unittest.TestCase):
    def _run_battery_test(self, percentages, button_states):
        battery = _Battery(percentages)
        display = _Display()
        hub = SimpleNamespace(
            battery=battery,
            display=display,
            buttons=_Buttons(button_states),
        )
        fake_core = ModuleType("core")
        fake_core.battery_percent = battery.battery_percent
        fake_core.hub = hub
        fake_menu = ModuleType("menu")
        fake_menu.RETURN_TO_TEST_MENU = "return_to_test_menu"
        fake_parameters = ModuleType("pybricks.parameters")
        fake_parameters.Button = _Button
        fake_tools = ModuleType("pybricks.tools")
        fake_tools.wait = Mock()
        fake_pybricks = ModuleType("pybricks")
        fake_pybricks.__path__ = []

        module_path = Path(__file__).resolve().parents[1] / "battery_test.py"
        spec = importlib.util.spec_from_file_location(
            "battery_test_under_test", str(module_path)
        )
        module = importlib.util.module_from_spec(spec)
        replacements = {
            "core": fake_core,
            "menu": fake_menu,
            "pybricks": fake_pybricks,
            "pybricks.parameters": fake_parameters,
            "pybricks.tools": fake_tools,
        }
        with patch.dict(sys.modules, replacements):
            spec.loader.exec_module(module)
            result = module.run()
        return display.numbers, result, fake_tools.wait

    def test_clamps_display_to_one_through_ninety_nine_and_left_exits(self):
        numbers, result, wait = self._run_battery_test([0], [{_Button.LEFT}, set()])

        self.assertEqual(numbers, [1])
        self.assertEqual(result, "return_to_test_menu")
        wait.assert_not_called()

    def test_caps_full_charge_at_ninety_nine_and_right_exits(self):
        numbers, result, wait = self._run_battery_test([100], [{_Button.RIGHT}, set()])

        self.assertEqual(numbers, [99])
        self.assertEqual(result, "return_to_test_menu")
        wait.assert_not_called()

    def test_refreshes_the_display_while_waiting_for_an_exit_button(self):
        numbers, result, wait = self._run_battery_test(
            [41, 76],
            [set(), {_Button.RIGHT}, set()],
        )

        self.assertEqual(numbers, [41, 76])
        self.assertEqual(result, "return_to_test_menu")
        wait.assert_called_once_with(250)


if __name__ == "__main__":
    unittest.main()
