import requests
from config import WEATER_API

class Weather:
    def __init__(self, city):
        self.city = city

    def get_weather(self):
        resp = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={self.city}&appid={WEATER_API}&units=metric")
        if resp.status_code == 200:
            data = resp.json()
        else:
            print(resp.text)

        temperature = data['main']['temp']
        wind_speed = data['wind']['speed']
        cloudiness = data['clouds']['all']
        info_weather = data['weather'][0]['main']

        return(
                {"temperature":temperature, "wind_speed": wind_speed, "cloudiness":cloudiness, "info_weather": info_weather},
                f"Temperature: {temperature}℃ \nSpeed wind: {wind_speed} km/h \nCloudiness: {cloudiness}% \nWeather description: {info_weather}"
            )