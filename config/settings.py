from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-6-9z93z95xr1czn904@f=t0uwm!vd8mb&x=voaoltc8wnydwf2'

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [

    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'myapp.apps.MyappConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

LANGUAGE_CODE = 'ru-ru'

TIME_ZONE = 'Europe/Moscow'

USE_I18N = True

USE_TZ = True

STATIC_URL = 'static/'

STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static'), ]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

JAZZMIN_SETTINGS = {
    'site_title': 'кондитерская',
    'site_header': 'панель управления магазина',
    'site_brand': 'Кондитерская😎',

    'welcome_sign': 'добро пожаловать в управления магазина',

    'custom_css' : 'css/custom_admin.css',
    'copyright' : 'ЭтоСуперКондитерская🙂',

    'search_model': ['myapp.Product', 'myapp.Review'],

    'show_sidebar': True,
    'navigation_expanded': True,

    'topmenu_links': [
        {
            'name': 'СУПЕРПУПЕРМАГАЗИН',
            'url': 'admin:index',
        },
        {
            'name': 'google',
            'url': 'https://www.google.com',
            'new_window': True,
        }
    ],

    "icons": {
        "myapp.Review": "fas fa-tag",
        "myapp.Product": "fas fa-cookie",
    },
    'related_modal_active': False,
    'show_ui_builder' : True,
    'show_theme_chooser' : True,
}

JAZZMIN_UI_TWEAKS = {
    "theme": "cyborg", #solar lux darkly etc cyborg minty

    "navbar_small_text": True,
    "footer_small_text": True,
    "body_small_text": True,

    "brand_colour": "navbar-warning",
    "accent": "accent-warning",

    "navbar": "navbar-warning navbar-light",
    "no_navbar_border": True,

    "sidebar": "sidebar-light-info",
    "sidebar_nav_small_text": True,

}