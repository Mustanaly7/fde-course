import httpx
from pydantic import BaseModel

URL = "https://api.open-meteo.com/v1/forecast"
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

# Practice: calling APIs

# 1. Several cities
# 2. Fail clearly


class GeocodingResult(BaseModel):
    name: str
    latitude: float
    longitude: float


class GeocodingResponse(BaseModel):
    results: list[GeocodingResult] | None = None


class CurrentWeather(BaseModel):
    time: str
    temperature_2m: float
    wind_speed_10m: float


class Forecast(BaseModel):
    latitude: float
    longitude: float
    current: CurrentWeather


CITIES = {
    "Karachi": (24.86, 67.01),
    "Lahore": (31.55, 74.34),
    "Islamabad": (33.69, 73.06),
    "Quetta": (30.18, 66.98),
    "Gilgit": (95, 66.98),
}


def weather_for(name: str) -> Forecast:
    latitude, longitude = find_city(name)
    return get_forecast(latitude, longitude)


def find_city(name: str) -> tuple[float, float]:
    response = httpx.get(
        GEOCODING_URL,
        params={"name": name, "count": 1},
        timeout=10,
    )
    response.raise_for_status()
    data = GeocodingResponse.model_validate(response.json())

    if not data.results:
        raise ValueError(f"No city found matching '{name}'")

    result = data.results[0]
    return result.latitude, result.longitude


def get_forecast(latitude: float, longitude: float) -> Forecast:
    response = httpx.get(
        URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,wind_speed_10m",
        },
        timeout=10,
    )
    response.raise_for_status()
    return Forecast.model_validate(response.json())


# for city, (lat, lon) in CITIES.items():
#     try:
#         forecast = get_forecast(lat, lon)
#         print(f"{city}: {forecast.current.temperature_2m}°C")
#     except httpx.HTTPStatusError as e:
#         print(f"{city}: failed — {e.response.status_code} {e.response.reason_phrase}")

try:
    forecast = weather_for("Multan")
    print(f"Multan: {forecast.current.temperature_2m}°C")
except ValueError as e:
    print(e)
