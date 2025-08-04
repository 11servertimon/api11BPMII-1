from django.contrib import admin
from .models import MilitaryPersonnel

class MilitaryPersonnelAdmin(admin.ModelAdmin):
    list_display = (
        'war_name', 'full_name', 'registration_number', 
        'post', 'rank', 'upm', 'situation'
    )
    list_filter = (
        'area', 'upm', 'post', 'rank', 
        'situation', 'gender', 'marital_status'
    )
    search_fields = (
        'war_name', 'full_name', 'registration_number', 
        'cpf', 'pmma_id', 'email'
    )
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Dados Básicos', {
            'fields': (
                'registration_number', 'war_name', 'full_name', 
                'cpf', 'birth_date', 'email', 'gender'
            )
        }),
        ('Dados Militares', {
            'fields': (
                'area', 'upm', 'municipality', 'post', 'rank', 
                'cadre', 'classified_upm', 'serving_upm', 
                'situation', 'activity', 'destination', 
                'location', 'behavior'
            )
        }),
        ('Uniforme', {
            'fields': (
                'shirt_size', 'gandola_size', 'pants_size', 
                'foot_size', 'headgear_size'
            )
        }),
        ('Datas Importantes', {
            'fields': (
                'inclusion_date', 'last_promotion_date'
            )
        }),
        ('Documentos', {
            'fields': (
                'pmma_id', 'driver_license', 'driver_license_expiry', 
                'driver_license_category'
            )
        }),
        ('Outros Dados', {
            'fields': (
                'voter_registration', 'bank', 'address', 
                'height', 'weight', 'marital_status', 'education_level'
            )
        }),
    )

admin.site.register(MilitaryPersonnel, MilitaryPersonnelAdmin)