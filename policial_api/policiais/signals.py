# signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
import logging
from policiais.models import Policial  # Certifique-se de que o modelo está sendo importado corretamente

@receiver(post_save, sender=Policial)
def notify_policial_save(sender, instance, created, **kwargs):
    if created:
        logging.getLogger(__name__).info(f'Novo policial {instance.nome} foi criado!')
