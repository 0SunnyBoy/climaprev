"""Informative rain occurrence; independent of reference-v1 impact thresholds."""

from dataclasses import dataclass
from datetime import date
from typing import Literal

from climaprev.application.query_result import ForecastDay
from climaprev.application.weather_codes import RAIN_CODES, SNOW_CODES

POSSIBLE_RAIN_PCT = 30.0
LIKELY_RAIN_PCT = 70.0
TRACE_RAIN_MM = 0.1


@dataclass(frozen=True, slots=True)
class WeatherNotice:
    date: date
    type: Literal["rain"]
    likelihood: Literal["possible", "likely"]
    probability_max_pct: float | None
    precipitation_sum_mm: float | None
    precipitation_max_hourly_mm: float | None
    basis: tuple[str, ...]
    message: str
    policy_version: str = "weather-notices-v1"


def rain_notices(days: tuple[ForecastDay, ...]) -> tuple[WeatherNotice, ...]:
    notices: list[WeatherNotice] = []
    for day in days:
        # Precipitation probability/amount may describe snow, not liquid rain.
        if day.weather_code in SNOW_CODES:
            continue
        probability = day.precipitation_probability_max_pct
        basis: list[str] = []
        if probability is not None and probability >= POSSIBLE_RAIN_PCT:
            basis.append("probability")
        if (day.precipitation_sum_mm is not None
                and day.precipitation_sum_mm >= TRACE_RAIN_MM):
            basis.append("daily_amount")
        if (day.precipitation_max_hourly_mm is not None
                and day.precipitation_max_hourly_mm >= TRACE_RAIN_MM):
            basis.append("hourly_amount")
        if day.weather_code in RAIN_CODES:
            basis.append("weather_code")
        if not basis:
            continue
        likely = probability is not None and probability >= LIKELY_RAIN_PCT
        notices.append(WeatherNotice(
            date=day.date, type="rain", likelihood="likely" if likely else "possible",
            probability_max_pct=probability, precipitation_sum_mm=day.precipitation_sum_mm,
            precipitation_max_hourly_mm=day.precipitation_max_hourly_mm, basis=tuple(basis),
            message=("Alta probabilidade de chuva no dia."
                     if likely else "Possibilidade de chuva indicada na previsão."),
        ))
    return tuple(notices)
