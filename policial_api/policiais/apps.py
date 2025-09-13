# policiais/apps.py
from django.apps import AppConfig
import logging
from .handlers import DatabaseHandler  # Certifique-se de que DatabaseHandler esteja no caminho correto

class PoliciaisConfig(AppConfig):
    name = 'policiais'

    def ready(self):
        # Configuração de logging
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.DEBUG)

        # Adicionando o handler de logging ao logger
        logger.addHandler(DatabaseHandler())  # Adiciona o handler de banco de dados
