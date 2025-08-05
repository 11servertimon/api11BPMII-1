# policiais/admin.py
from django.contrib import admin
from .models import Policial

@admin.register(Policial)
class PolicialAdmin(admin.ModelAdmin):
    list_display = ('nome', 'numero_identificacao', 'patente', 'batalhao', 'data_ingresso')
    search_fields = ('nome', 'numero_identificacao')
    list_filter = ('patente', 'batalhao')