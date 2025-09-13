# apps.py
from django.apps import AppConfig
import logging

class PoliciaisConfig(AppConfig):
    name = 'policiais'

    def ready(self):
        from .handlers import DatabaseHandler  # Importação do handler dentro de 'ready()'
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.DEBUG)
        logger.addHandler(DatabaseHandler())  # Adicionando o handler ao logger
