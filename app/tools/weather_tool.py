import logging
import requests

from app.utils.config import settings

logger = logging.getLogger("multi_agent_rag")


WEATHER_CONDITIONS = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing Rime Fog",
    51: "Light Drizzle",
    53: "Moderate Drizzle",
    55: "Dense Drizzle",
    61: "Light Rain",
    63: "Moderate Rain",
    65: "Heavy Rain",
    71: "Light Snow",
    73: "Moderate Snow",
    75: "Heavy Snow",
    80: "Rain Showers",
    81: "Moderate Rain Showers",
    82: "Violent Rain Showers",
    95: "Thunderstorm"
}


class WeatherTool:
    def __init__(self):
        self.default_city = settings.WEATHER_CITY
        self.default_latitude = settings.WEATHER_LATITUDE
        self.default_longitude = settings.WEATHER_LONGITUDE

    def _get_coordinates(
        self,
        city: str
    ):
        try:
            response = requests.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={
                    "name": city,
                    "count": 1,
                    "language": "en",
                    "format": "json"
                },
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            logger.info(
                f"Geocoding response: {data}"
            )

            results = data.get("results")

            if not results:
                return None

            city_data = results[0]

            latitude = city_data.get("latitude")
            longitude = city_data.get("longitude")
            city_name = city

            if (
                latitude is None or
                longitude is None
            ):
                return None

            return (
                latitude,
                longitude,
                city_name
            )

        except Exception as exc:
            logger.exception(
                f"Geocoding failed: {exc}"
            )

            return None

    def get_current_weather(
        self,
        city: str = None
    ):
        try:
            if city:
                coordinates = self._get_coordinates(
                    city
                )

                if coordinates is None:
                    return {
                        "success": False,
                        "message": (
                            f"Unable to find city "
                            f"'{city}'."
                        )
                    }

                latitude, longitude, city_name = (
                    coordinates
                )

            else:
                latitude = (
                    self.default_latitude
                )

                longitude = (
                    self.default_longitude
                )

                city_name = (
                    self.default_city
                )

            response = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current_weather": True
                },
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            weather = data["current_weather"]

            weather_code = weather[
                "weathercode"
            ]

            result = {
                "city": city_name,
                "temperature": (
                    f"{weather['temperature']}°C"
                ),
                "wind_speed": (
                    f"{weather['windspeed']} km/h"
                ),
                "weather_condition": (
                    WEATHER_CONDITIONS.get(
                        weather_code,
                        "Unknown"
                    )
                )
            }

            logger.info(
                "Weather data retrieved successfully."
            )

            return result

        except Exception as exc:
            logger.exception(
                f"Weather API failed: {exc}"
            )

            return {
                "success": False,
                "message": (
                    "Unable to retrieve weather "
                    "data at the moment."
                )
            }