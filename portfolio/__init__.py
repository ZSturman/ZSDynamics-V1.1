import datetime
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import random
import os

from .dash_application import create_dash_application

# Keep SQLAlchemy for any data usage, but remove Flask-Mail entirely —
# the project will be deployed as a static site and will not send email.
db = SQLAlchemy()
app = Flask(__name__)

# Decide environment from Flask config if present, else FLASK_ENV, else default
env = app.config.get("ENV") or os.environ.get("FLASK_ENV", "development")

if env == "production":
    app.config.from_object("config.ProductionConfig")
elif env == "testing":
    app.config.from_object("config.TestingConfig")
else:
    app.config.from_object("config.DevelopmentConfig")

# Initialize DB and attach dash app. No mail initialization.
db.init_app(app)
create_dash_application(app)

from portfolio import routes