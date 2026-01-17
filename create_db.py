from webapp import db, create_app
app = create_app()
with app.app_context():
    db.create_all()
    print("База данных и таблицы созданы успешно!")
#db.create_all(app=create_app())