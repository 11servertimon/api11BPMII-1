# policiais/signals.py
import logging
from django.db.models.signals import app_ready
from django.dispatch import receiver
from policiais.handlers import DatabaseHandler  # Importando o DatabaseHandler

@receiver(app_ready)
def configure_logging(sender, **kwargs):
    logging.basicConfig(level=logging.DEBUG)  # Configuração de logging básica
    logger = logging.getLogger(__name__)

    # Configurar o DatabaseHandler
    logger.addHandler(DatabaseHandler())
