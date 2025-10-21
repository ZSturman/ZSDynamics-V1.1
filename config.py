import os


class Config(object):
    """Base configuration.

    This file intentionally avoids reading a project-level `config` object
    (for a static-site deployment we prefer environment variables or
    safe defaults). All MAIL_* settings were removed because the app will
    no longer send email.
    """

    DEBUG = False
    TESTING = False

    # Use environment variables with sensible defaults so the app can run
    # in a static / minimal hosting environment.
    SECRET_KEY = os.environ.get('SECRET_KEY', 'change-me')
    SQLALCHEMY_DATABASE_URI = os.environ.get('SQLALCHEMY_DATABASE_URI', 'sqlite:///zsdynamics.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Mailing list text (kept for template copy) — no mail sending will occur
    MAILING_LIST_TXT_LIST = [
        "Unlock the secrets to better data-driven decisions with exclusive insights and analysis",
        "Sign up now for personalized tips delivered straight to your inbox",
        "Join Zachary's community of data science enthusiasts and receive the latest news, tutorials, and case studies in your inbox",
        "Be the first to know the latest breakthroughs in data science - sign up for Zachary's newsletter now",
    ]

class ProductionConfig(Config):
    WELCOME_BASKET_LINK = "zsdynamics.com/portfolio"

class DevelopmentConfig(Config):
    DEBUG = True
    WELCOME_BASKET_LINK = "http://127.0.0.1:5000/portfolio"
    PERMANENT_SESSION_LIFETIME = 20

class TestingConfig(Config):
    TESTING = True