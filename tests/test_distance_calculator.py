"""Unit tests for distance and radio-horizon calculations."""

import math

from distance_calculator import calculate_3d_distance, calculate_radio_horizon


def _aircraft(lat: float, lon: float, alt_m: float = 10000) -> dict:
    return {
        "latitude": lat,
        "longitude": lon,
        "geo_altitude": alt_m,
    }


def test_calculate_3d_distance_same_position_zero():
    ac = _aircraft(40.0, -75.0, 10000)
    assert calculate_3d_distance(ac, ac) == 0.0


def test_calculate_3d_distance_increases_with_separation():
    a = _aircraft(40.0, -75.0, 10000)
    b = _aircraft(41.0, -75.0, 10000)
    assert calculate_3d_distance(a, b) > 0


def test_calculate_radio_horizon_grows_with_altitude():
    low = _aircraft(0.0, 0.0, 1000)
    high = _aircraft(0.0, 0.0, 12000)
    assert calculate_radio_horizon(low, low) < calculate_radio_horizon(high, high)


def test_calculate_radio_horizon_symmetric_pair():
    a = _aircraft(10.0, 20.0, 8000)
    b = _aircraft(11.0, 21.0, 6000)
    d_ab = calculate_radio_horizon(a, b)
    d_ba = calculate_radio_horizon(b, a)
    assert math.isclose(d_ab, d_ba)
