from flask import Flask, render_template, flash, redirect, url_for
from flask_login import LoginManager, login_user, logout_user, current_user, login_required

from webapp.forms import LoginForm
from webapp.model import db

from webapp.weather import weather_by_city
from webapp.model import News
from webapp.model import User


def create_app():
    app = Flask(__name__)
    app.config.from_pyfile('config.py')
    db.init_app(app)

    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'login'

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(user_id)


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
    @app.route('/login')
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('hello'))
        title = 'Авторизация'
        login_form = LoginForm()
        return render_template('login.html', page_title=title, form=login_form)

    @app.route('/process-login', methods=['POST'])
    def process_login():
        form = LoginForm()

        if form.validate_on_submit():
            user = User.query.filter(User.username == form.username.data).first()
            if user and user.check_password(form.password.data):
                login_user(user)
                flash('Вы вошли на сайт')
                return redirect(url_for('hello'))
        flash('Неправильное имя пользователя или пароль')
        return redirect(url_for('login'))

    @app.route('/logout')
    def logout():
        logout_user()
        flash('Вы успешно разлогинились')
        return redirect(url_for('hello'))

    @app.route('/admin')
    @login_required
    def admin_hello():
        if current_user.is_admin:
            return 'Привет админ'
        else:
            return 'Ты не админ'

    return app
