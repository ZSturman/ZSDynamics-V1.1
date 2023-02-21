import datetime
from flask import Flask
from flask_mail import Mail, Message
from flask_sqlalchemy import SQLAlchemy
import random

from .dash_application import create_dash_application

db=SQLAlchemy()
app = Flask(__name__)

if app.config['ENV'] == "production":
    app.config.from_object('config.ProductionConfig')
elif app.config['ENV'] == 'testing':
    app.config.from_object('config.TestingConfig')
else:
    app.config.from_object("config.DevelopmentConfig")

mail = Mail()
mail.init_app(app)

create_dash_application(app)

from portfolio import routes