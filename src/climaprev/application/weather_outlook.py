"""Dated measurement peaks, distinct from impact risk and official warnings."""

from dataclasses import dataclass
from datetime import date
from typing import Literal

from climaprev.application.query_result import ForecastDay
from climaprev.application.weather_codes import SNOW_CODES
from climaprev.domain.units import TemperatureUnit

Band = Literal["none", "light", "moderate", "strong", "very_strong",
               "below_attention", "attention", "danger", "extreme", "descriptive"]


@dataclass(frozen=True, slots=True)
class MeasurementPeak:
    metric: str
    value: float
    unit: str
    band: Band
    dates: tuple[date, ...]
    valid_days: int
    reference: Literal["wmo-guide8", "inmet-guidance", "descriptive"]


@dataclass(frozen=True, slots=True)
class RainIntensityThresholds:
    moderate_mm_h: float = 2.5
    strong_mm_h: float = 10.0
    very_strong_mm_h: float = 50.0


@dataclass(frozen=True, slots=True)
class GustAttentionThresholds:
    attention_kmh: float = 40.0
    elevated_kmh: float = 60.0
    very_elevated_kmh: float = 100.0


RAIN_INTENSITY = RainIntensityThresholds()
GUST_ATTENTION = GustAttentionThresholds()


def hourly_rain_band(value: float) -> Band:
    # WMO-No.8 (2008), ch.14 annex; applied to hourly forecast amounts, not
    # instantaneous observations. This is intensity, not impact risk.
    if value <= 0:
        return "none"
    if value < RAIN_INTENSITY.moderate_mm_h:
        return "light"
    if value < RAIN_INTENSITY.strong_mm_h:
        return "moderate"
    if value < RAIN_INTENSITY.very_strong_mm_h:
        return "strong"
    return "very_strong"


def gust_band(value: float) -> Band:
    # Continuous-value adaptation of the federal guide's 40–60 / 61–99 / >100.
    if value < GUST_ATTENTION.attention_kmh:
        return "below_attention"
    if value <= GUST_ATTENTION.elevated_kmh:
        return "attention"
    if value <= GUST_ATTENTION.very_elevated_kmh:
        return "danger"
    return "extreme"


def measurement_peaks(days: tuple[ForecastDay, ...], unit: TemperatureUnit) -> tuple[MeasurementPeak, ...]:
    metrics = (
        ("precipitation_max_hourly_mm", "mm/h", False),
        ("precipitation_sum_mm", "mm/day", False),
        ("wind_gust_max_kmh", "km/h", False),
        ("wind_max_kmh", "km/h", False),
        ("temperature_max", unit.value, False),
        ("temperature_min", unit.value, True),
        ("humidity_mean_pct", "%", True),
    )
    peaks: list[MeasurementPeak] = []
    for metric, measurement_unit, minimum in metrics:
        values = [(day.date, value) for day in days
                  if (value := getattr(day, metric)) is not None]
        if not values:
            continue
        value = min(v for _, v in values) if minimum else max(v for _, v in values)
        band: Band = "descriptive"
        reference: Literal["wmo-guide8", "inmet-guidance", "descriptive"] = "descriptive"
        if metric == "precipitation_max_hourly_mm":
            # Precipitation is not necessarily liquid rain when snow is forecast.
            if all(day.weather_code not in SNOW_CODES for day in days
                   if day.precipitation_max_hourly_mm == value):
                band, reference = hourly_rain_band(value), "wmo-guide8"
        elif metric == "wind_gust_max_kmh":
            band, reference = gust_band(value), "inmet-guidance"
        peaks.append(MeasurementPeak(
            metric=metric, value=value, unit=measurement_unit, band=band,
            dates=tuple(sorted(day for day, number in values if number == value)),
            valid_days=len(values), reference=reference,
        ))
    return tuple(peaks)
