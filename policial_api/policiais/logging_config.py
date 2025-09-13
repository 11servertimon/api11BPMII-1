# logging_config.py
import logging

# Certifique-se de que o caminho para o DatabaseHandler está correto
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
            'class': 'policiais.handlers.DatabaseHandler',  # Verifique se o caminho está correto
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
