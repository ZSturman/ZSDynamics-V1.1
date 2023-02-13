import datetime
from flask import Flask
from flask_mail import Mail, Message
from flask_sqlalchemy import SQLAlchemy
import random

from .dash_application import create_dash_application

db=SQLAlchemy()

app = Flask(__name__)

app.config['SECRET_KEY'] = 'REMOVED'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

app.config['DEBUG'] = True
app.config['TESTING'] = False

app.config['MAIL_SERVER'] = "smtp.gmail.com"
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_DEBUG'] = True

app.config['MAIL_USERNAME'] = "zacharysturman@zsdynamics.com"
app.config['MAIL_PASSWORD'] = "REMOVED"

app.config['MAIL_DEFAULT_SENDER'] = ("Zachary from ZSDynamics.com", "ZS@ZSDynamics.com")
app.config['MAIL_MAX_EMAILS'] = "None"
#app.config['MAIL_SUPRESS_SEND'] = True
app.config['MAIL_ASCII_ATTACHMENTS'] = "False"

app.config['BOOTSTRAP_SERVE_LOCAL'] = True

mail = Mail()
mail.init_app(app)

create_dash_application(app)







from portfolio import routes