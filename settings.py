from os import environ

SESSION_CONFIGS = [
    dict(
        name='TruckLeasing',
        app_sequence=['TruckLeasing'],
        num_demo_participants=1,
    ),
]

# if you set a property in SESSION_CONFIG_DEFAULTS, it will be inherited by all configs
# in SESSION_CONFIGS, except those that explicitly override it.
# the session config can be accessed from methods in your apps as self.session.config,
# e.g. self.session.config['participation_fee']

SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00,
    participation_fee=0.00,
    doc=""
)

PARTICIPANT_FIELDS = []
SESSION_FIELDS = []

# ISO-639 code
# for example: de, fr, ja, ko, zh-hans
LANGUAGE_CODE = 'en'

# e.g. EUR, GBP, CNY, JPY
REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = False

ADMIN_USERNAME = 'admin'
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = environ.get('OTREE_ADMIN_PASSWORD', 'admin123')

DEMO_PAGE_INTRO_HTML = """
Welcome to the Truck Leasing Decision Experiment
"""

SECRET_KEY = 'truck-leasing-secret-key-2024'

INSTALLED_APPS = ['otree']

# Database configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': 'db.sqlite3',
    }
}

# Production settings for Heroku
if environ.get('OTREE_PRODUCTION'):
    try:
        import dj_database_url
        DATABASES['default'] = dj_database_url.config(
            conn_max_age=600, conn_health_checks=True
        )
    except ImportError:
        # Fallback if dj_database_url is not available
        pass
    ALLOWED_HOSTS = ['*']
    DEBUG = False
else:
    DEBUG = True
    ALLOWED_HOSTS = ['localhost', '127.0.0.1']