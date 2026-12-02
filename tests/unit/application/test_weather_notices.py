from dataclasses import replace

import pytest
from tests.support.forecast import forecast

from climaprev.application.query_result import response_day
from climaprev.application.weather_notices import rain_notices
from climaprev.domain.units import TemperatureUnit


@pytest.mark.parametrize("probability,amount,hourly,code,expected", [
    (100, 5, 1.3, 80, "likely"), (70, 0, 0, 0, "likely"),
    (69.9, 0, 0, 0, "possible"), (30, 0, 0, 0, "possible"),
    (29.9, 0, 0, 0, None), (None, 0.1, None, None, "possible"),
    (None, 0.09, None, None, None), (None, None, 0.1, None, "possible"),
    (None, None, None, 61, "possible"), (None, None, None, None, None),
    (0, 0, 0, 0, None), (100, 5, 1, 73, None),
])
def test_rain_occurrence_boundaries(probability, amount, hourly, code, expected):
    day = replace(forecast().days[0], precipitation_probability_max_pct=probability,
                  precipitation_sum_mm=amount, precipitation_max_hourly_mm=hourly,
                  weather_code=code)
    notices = rain_notices((response_day(day, TemperatureUnit.CELSIUS),))
    if expected is None:
        assert notices == ()
    else:
        assert notices[0].likelihood == expected
        assert notices[0].probability_max_pct == probability
        assert notices[0].precipitation_sum_mm == amount
        assert notices[0].policy_version == "weather-notices-v1"
        assert notices[0].basis
