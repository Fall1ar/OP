from core import battery_percent, hub
from menu import RETURN_TO_TEST_MENU
from pybricks.parameters import Button
from pybricks.tools import wait


NAME = "Проверка батареи"
COLOR = "GREEN"
REFRESH_INTERVAL_MS = 250


def _wait_for_release():
    while hub.buttons.pressed():
        wait(10)


def run():
    while True:
        percent = battery_percent()
        hub.display.number(max(1, min(99, percent)))

        pressed = hub.buttons.pressed()
        if Button.LEFT in pressed or Button.RIGHT in pressed:
            _wait_for_release()
            return RETURN_TO_TEST_MENU

        wait(REFRESH_INTERVAL_MS)
