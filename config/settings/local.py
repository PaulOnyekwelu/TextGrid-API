from .base import *  # noqa
from .base import env

# SECURITY WARNING: keep the secret key used in production secret!
# SECRET_KEY = "C5iV6MageCvnYcVHq-9PRyHmW3ui4rQ9o5kRY-QY_xbJeunIw3Y"
SECRET_KEY = env(
    "DJANGO_SECRET_KEY",
    default="C5iV6MageCvnYcVHq-9PRyHmW3ui4rQ9o5kRY-QY_xbJeunIw3Y",
)

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

CSRF_TRUSTED_ORIGINS = [
    "http://localhost:8000",
    "http://0.0.0.0:8000",
    "http://localhost:8080",
    "http://0.0.0.0:8080",
]
ALLOWED_HOSTS = ["api", "localhost", "127.0.0.1"]

# EMAIL_BACKEND = "djcelery_email.backends.CeleryEmailBackend"
# EMAIL_HOST = env("EMAIL_HOST", default="mailhog")
# EMAIL_PORT = env("EMAIL_PORT")
# DEFAULT_FROM_EMAIL = "paulonyekweluo@gmail.com"
# DOMAIN = env("DOMAIN")
# SITE_NAME = "Authors Haven"

# Email
# https://docs.djangoproject.com/en/6.1/topics/email/#topic-email-configuration

MAILERS = {
    "default": {
        "BACKEND": "djcelery_email.backends.CeleryEmailBackend",
        "OPTIONS": {
            "host": env("EMAIL_HOST", default="mailhog"),
            "port": env("EMAIL_PORT"),
            "default_from_email": "paulonyekweluo@gmail.com",
            "domain": env("DOMAIN"),
            "site_name": "TextGrid API"
        }
    },
}
