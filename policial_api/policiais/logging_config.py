# policiais/logging_config.py
import logging
from policiais.handlers import DatabaseHandler  # Importe o DatabaseHandler corretamente

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'DEBUG',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': 'logs/app.log',
            'maxBytes': 1024 * 1024 * 5,
            'backupCount': 3,
        },
        'console': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
        },
        'database': {
            'level': 'INFO',
            'class': 'policiais.handlers.DatabaseHandler',  # Usando o caminho correto para DatabaseHandler
        },
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'file', 'database'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}
