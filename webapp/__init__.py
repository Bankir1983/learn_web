from flask import Flask, render_template
from webapp.model import db

from webapp.weather import weather_by_city
from webapp.model import News


def create_app():
    app = Flask(__name__)
    app.config.from_pyfile('config.py')
    db.init_app(app)

    @app.route('/')
    def hello():
        weather = weather_by_city(app.config["WEATHER_DEFAULT_CITY"])
        if weather and 'fact' in weather:
            weather_info = {
                'temp': weather['fact']['temp'],
                'feels_like': weather['fact']['feels_like'],
                'condition': weather['fact']['condition'],
                'humidity': weather['fact']['humidity']
            }
            error_message = None
        else:
            weather_info = None
            error_message = "Сервис погоды временно не доступен"
            print("Рекомендация: проверьте API-ключ Яндекс.Погоды")

        news_list = News.query.order_by(News.published.desc()).all()
        return render_template('index.html', weather_info=weather_info, error_message=error_message, news_list=news_list)
    return app
