from .base import * # noqa
from .base import env

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = env(
    "DJANGO_SECRET_KEY", default="C5iV6MageCvnYcVHq-9PRyHmW3ui4rQ9o5kRY-QY_xbJeunIw3Y"
)

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# ALLOWED_HOSTS = []
CSRF_TRUSTED_ORIGINS = ["http://localhost:8080"]
