from .base import *
import os

DEBUG = True

ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")

# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.sqlite3",
#         "NAME": BASE_DIR / "db.sqlite3",
#     }
# }


DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("POSTGRES_DB", "mydb_prod"),
        "USER": os.getenv("POSTGRES_USER", "myuser_prod"),
        "PASSWORD": os.getenv("POSTGRES_PASSWORD", "mypassword_prod"),
        "HOST": os.getenv("POSTGRES_HOST", "prod-db-server"),
        "PORT": os.getenv("POSTGRES_PORT", 5432),
    }
}

CORS_ALLOW_ALL_ORIGINS = True
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
