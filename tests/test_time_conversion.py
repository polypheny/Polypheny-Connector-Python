import datetime

import pytest

from polypheny.serialize import proto2py, py2proto


@pytest.mark.parametrize('value, millis', [
    (datetime.time(15, 19, 10), 55150000),
    (datetime.time(15, 19, 10, 500000), 55150500),
    (datetime.time(23, 59, 59, 999000), 86399999),
])
def test_time_keeps_milliseconds(value, millis):
    proto = py2proto(value)
    assert proto.time.time == millis
    assert proto2py(proto) == value


def test_time_drops_microseconds():
    assert proto2py(py2proto(datetime.time(23, 59, 59, 999999))) == datetime.time(23, 59, 59, 999000)
