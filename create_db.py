from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from db import db   # this imports the db object from db.py
import os

def create_app():
    app = Flask(_name_)

    # UNIQUE DATABASE NAME (change "group8_database" to your group name)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///group8_database.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # initialize database
    db.init_app(app)

    return app


if _name_ == "_main_":
    app = create_app()

    with app.app_context():
        db.create_all()
        print("📌 Database created successfully!")