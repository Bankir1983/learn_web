from flask import current_app
import requests
def weather_by_city(city_name):
    city_coordinates = {
        'Moscow': (55.7558, 37.6173),
        'Tomsk': (56.4977, 84.9744),
        'London': (51.5074, -0.1278)
    }
    if city_name in city_coordinates:
        lat, lon = city_coordinates[city_name]
    else:
        print(f'Город {city_name} не найден в базе')
        return None

    weather_url = current_app.config["WEATHER_URL"]

    params = {
        'lat': lat,
        'lon': lon,
        'lang': 'ru_RU',
        'hours': False,
        'extra': False
    }
    headers = {
        'X-Yandex-API-Key': current_app.config["WEATHER_API_KEY"]
    }

    try:
        result = requests.get(weather_url, params=params, headers=headers)
        result.raise_for_status()
        weather = result.json()
        return weather
    except (ValueError, requests.exceptions.RequestException):
        print(f'Ошибка при запросе погоды:{ValueError, requests.exceptions.RequestException }')
        return None
if __name__=='__main__':
    weather_data = weather_by_city('Tomsk')
    if weather_data:
        print(f"Температура: {weather_data['fact']['temp']}°C")
        print(f"Ощущается как: {weather_data['fact']['feels_like']}°C")
        print(f"Описание: {weather_data['fact'] ['condition']}")

