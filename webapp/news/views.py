from flask import Blueprint, current_app, render_template
from webapp.news.models import News
from webapp.weather import weather_by_city

blueprint = Blueprint('news', __name__)


@blueprint.route('/')
def hello():
    weather = weather_by_city(current_app.config["WEATHER_DEFAULT_CITY"])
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
    return render_template('news/index.html', weather_info=weather_info, error_message=error_message, news_list=news_list)
