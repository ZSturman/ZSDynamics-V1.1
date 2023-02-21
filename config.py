import json

with open('/etc/config.json') as config_file:
    config = json.load(config_file)

class Config(object): 
    DEBUG = False
    TESTING = False
    
    """ EMAIL_ADDRESS = "zasturman@gmail.com"
    EMAIL_PASSWORD = "REMOVED"
    MAIL_PORT=465
    MAIL_USE_SSL=True
    MAIL_USE_TLS=False """
    
    SECRET_KEY = config.get('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = config.get('SQLALCHEMY_DATABASE_URI')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_DEBUG = True

    MAIL_USERNAME = config.get('MAIL_USERNAME')
    MAIL_PASSWORD = config.get('MAIL_PASSWORD')

    MAIL_DEFAULT_SENDER = ("Zachary from ZSDynamics.com", "ZS@ZSDynamics.com")
    MAIL_MAX_EMAILS = "None"

    MAILING_LIST_TXT_LIST = ["Unlock the secrets to better data-driven decisions with exclusive insights and analysis", "Sign up now for personalized tips delivered straight to your inbox", "Join Zachary's community of data science enthusiasts and receive the latest news, tutorials, and case studies in your inbox", "Be the first to know the latest breakthroughs in data science - sign up for Zachary's newsletter now"]

class ProductionConfig(Config):
    WELCOME_BASKET_LINK = "zsdynamics.com/portfolio"

class DevelopmentConfig(Config):
    DEBUG = True
    WELCOME_BASKET_LINK = "http://127.0.0.1:5000/portfolio"
    PERMANENT_SESSION_LIFETIME = 20

class TestingConfig(Config):
    TESTING = True