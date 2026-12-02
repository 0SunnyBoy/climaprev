from dataclasses import replace

import httpx
import pytest

from climaprev.api.deps import enforce_rate_limit, get_forecast_query_service
from climaprev.config import Settings
from climaprev.main import create_app
from tests.support.forecast import FakeProvider, forecast, service


@pytest.mark.asyncio
@pytest.mark.parametrize("unit", ["celsius", "fahrenheit"])
async def test_rain_notice_does_not_inflate_risk(unit):
    original = forecast()
    day = replace(original.days[0], temperature_min_c=20, temperature_max_c=30,
                  precipitation_sum_mm=5, precipitation_max_hourly_mm=1.3,
                  precipitation_probability_max_pct=100, weather_code=80, wind_gust_max_kmh=20)
    case = service(provider=FakeProvider(replace(original, days=(day,))))
    app = create_app(Settings(allowed_hosts=("testserver",)))
    app.dependency_overrides[get_forecast_query_service] = lambda: case
    app.dependency_overrides[enforce_rate_limit] = lambda: None
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),
                                  base_url="http://testserver") as client:
        for _ in range(2):
            response = await client.post("/api/v1/risk?include_weather_outlook=true", json={
                "location_text": "synthetic", "start_date": "2026-08-28",
                "temperature_unit": unit,
            })
            assert response.status_code == 200
            data = response.json()
            assert data["forecast_risk"]["level"] == "low"
            assert data["forecast_risk"]["policy_version"] == "reference-v1"
            assert data["weather_notices"][0]["likelihood"] == "likely"
            assert data["weather_notices"][0]["probability_max_pct"] == 100
            assert data["weather_notices"][0]["precipitation_sum_mm"] == 5
            assert data["weather_outlook"]["policy_version"] == "weather-outlook-v1"
            peaks = {p["metric"]: p for p in data["weather_outlook"]["peaks"]}
            assert peaks["precipitation_max_hourly_mm"]["band"] == "light"
            assert peaks["precipitation_max_hourly_mm"]["dates"] == ["2026-08-28"]
            assert data["official_alerts"]["status"] == "not_configured"

        compact = await client.post("/api/v1/risk", json={
            "location_text": "synthetic", "start_date": "2026-08-28",
        })
        assert compact.status_code == 200
        assert compact.json()["weather_notices"] == []
        assert compact.json()["weather_outlook"] is None
        expanded = await client.get("/api/v1/risk", params={
            "location_text": "synthetic", "start_date": "2026-08-28",
            "include_weather_outlook": "true",
        })
        assert expanded.status_code == 200
        assert expanded.json()["weather_notices"][0]["likelihood"] == "likely"
