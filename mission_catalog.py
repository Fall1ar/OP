from system_check import (
    COLOR as _system_check_color,
    NAME as _system_check_name,
    run as _system_check_run,
)
from battery_test import (
    COLOR as _battery_test_color,
    NAME as _battery_test_name,
    run as _battery_test_run,
)

# JSON-миссии из missions/*.json build_archive.py подставляет в этот каталог
# при сборке архива, поэтому в исходнике их нет.
MISSION_MODULES = (
)

TEST_MODULES = (
    ('system_check', _system_check_name, _system_check_run, _system_check_color),
    ("battery_test", _battery_test_name, _battery_test_run, _battery_test_color),
)
