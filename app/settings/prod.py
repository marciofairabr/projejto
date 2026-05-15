from .base import *

DEBUG = False

ALLOWED_HOSTS = ['seusite.com.br', 'www.seusite.com.br']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('POSTGRES_DB', 'cpf_db'),
        'USER': os.getenv('POSTGRES_USER', 'cpf_user'),
        'PASSWORD': os.getenv('POSTGRES_PASSWORD', 'cpf_pass'),
        'HOST': os.getenv('POSTGRES_HOST', 'db'),
        'PORT': '5432',
    }
}