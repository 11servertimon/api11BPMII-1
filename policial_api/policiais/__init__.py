# policiais/__init__.py
default_app_config = 'policiais.apps.PoliciaisConfig'

# Importa o signals para garantir que a configuração do logging aconteça após o carregamento dos apps
import policiais.signals
