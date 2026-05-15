from .base import *

DEBUG = True

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'cpf_db',
        'USER': 'cpf_user',
        'PASSWORD': 'cpf_pass',
        'HOST': 'db',
        'PORT': '5432',
    }
}