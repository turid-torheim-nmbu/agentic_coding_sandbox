import math
import pytest
from sensor_analysis import detect_spikes


def test_detect_spikes_basic():
    data = [10.0, 10.2, 9.8, 10.1, 25.0, 9.9]
    assert detect_spikes(data, threshold=2.0) == [4]


def test_detect_spikes_no_outliers():
    data = [5.0, 5.1, 4.9, 5.0]
    assert detect_spikes(data, threshold=2.0) == []


# TODO (Student): Add tests before running Copilot Agent Mode for:
# 1. Empty input list -> should return []
# 2. Constant values (std == 0) -> should return [] without ZeroDivisionError
# 3. Missing/invalid values (None, float('nan'), float('inf')) -> ignored in stats,
#    AND returned indices must still match the ORIGINAL input list positions!
