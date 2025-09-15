# from django.apps import AppConfig

# class PoliciaisConfig(AppConfig):
#     default_auto_field = 'django.db.models.BigAutoField'
#     name = 'policiais'


# policiais/apps.py
from django.apps import AppConfig

class PoliciaisConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'policiais'
    
    def ready(self):
        # Importa os sinais para que sejam registrados
        import policiais.signals