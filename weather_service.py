import requests


class WeatherService:

    BASE_URL = "https://wttr.in"

    def get_current_weather(self, city):

        url = f"{self.BASE_URL}/{city}?format=j1"

        try:

            response = requests.get(url, timeout=20)

            if response.status_code != 200:
                return None

            data = response.json()

            current = data["current_condition"][0]

            nearest = data["nearest_area"][0]

            return {

                "city": nearest["areaName"][0]["value"],

                "country": nearest["country"][0]["value"],

                "latitude": float(nearest["latitude"]),

                "longitude": float(nearest["longitude"]),

                "temperature": float(current["temp_C"]),

                "humidity": int(current["humidity"]),

                "pressure": int(current["pressure"]),

                "wind_speed": float(current["windspeedKmph"]),

                "description": current["weatherDesc"][0]["value"],

                "icon": current["weatherIconUrl"][0]["value"]

            }

        except Exception as e:

            print(e)

            return None