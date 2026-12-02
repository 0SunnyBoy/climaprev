from dataclasses import replace
from datetime import timedelta

import pytest
from tests.support.forecast import forecast

from climaprev.application.query_result import response_day
from climaprev.application.weather_outlook import gust_band, hourly_rain_band, measurement_peaks
from climaprev.domain.units import TemperatureUnit


@pytest.mark.parametrize("value,expected", [
    (0, "none"), (1.3, "light"), (2.49, "light"), (2.5, "moderate"), (9.99, "moderate"), (10, "strong"),
    (25, "strong"), (25.1, "strong"), (49.99, "strong"), (50, "very_strong"), (50.1, "very_strong"),
])
def test_rain_boundaries(value, expected):
    assert hourly_rain_band(value) == expected


@pytest.mark.parametrize("value,expected", [
    (17.5, "below_attention"), (39.9, "below_attention"), (40, "attention"),
    (42.1, "attention"), (60, "attention"), (60.1, "danger"),
    (100, "danger"), (100.1, "extreme"),
])
def test_gust_boundaries(value, expected):
    assert gust_band(value) == expected


def test_seven_days_keep_peaks_dates_ties_and_missing_coverage():
    source = forecast().days[0]
    days = tuple(response_day(replace(source, date=source.date + timedelta(days=i),
        precipitation_max_hourly_mm=30 if i in (2, 5) else 1,
        wind_gust_max_kmh=80 if i == 4 else 10,
        humidity_mean_pct=None if i == 1 else 70), TemperatureUnit.CELSIUS) for i in range(7))
    peaks = {peak.metric: peak for peak in measurement_peaks(days, TemperatureUnit.CELSIUS)}
    rain = peaks["precipitation_max_hourly_mm"]
    assert rain.value == 30
    assert rain.band == "strong"
    assert rain.dates == (source.date + timedelta(days=2), source.date + timedelta(days=5))
    assert peaks["wind_gust_max_kmh"].dates == (source.date + timedelta(days=4),)
    assert peaks["humidity_mean_pct"].valid_days == 6
    assert peaks["humidity_mean_pct"].band == "descriptive"


def test_unknown_values_are_omitted_and_fahrenheit_is_not_relabelled():
    day = response_day(replace(forecast().days[0], precipitation_max_hourly_mm=None,
                              temperature_max_c=40), TemperatureUnit.FAHRENHEIT)
    peaks = {p.metric: p for p in measurement_peaks((day,), TemperatureUnit.FAHRENHEIT)}
    assert "precipitation_max_hourly_mm" not in peaks
    assert peaks["temperature_max"].value == 104
    assert peaks["temperature_max"].unit == "fahrenheit"
    assert peaks["temperature_max"].band == "descriptive"
