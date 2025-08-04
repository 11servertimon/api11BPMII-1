from rest_framework import serializers
from .models import MilitaryPersonnel
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

class MilitaryPersonnelSerializer(serializers.ModelSerializer):
    class Meta:
        model = MilitaryPersonnel
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')
    
    def validate_cpf(self, value):
        # Add CPF validation logic here
        if not value.isdigit():
            raise serializers.ValidationError("CPF deve conter apenas números")
        if len(value) != 11:
            raise serializers.ValidationError("CPF deve ter 11 dígitos")
        return value
    
    def validate_email(self, value):
        if value:
            try:
                validate_email(value)
            except ValidationError:
                raise serializers.ValidationError("Email inválido")
        return value
    
    def validate(self, data):
        # Add cross-field validation if needed
        if data.get('driver_license') and not data.get('driver_license_category'):
            raise serializers.ValidationError(
                "Categoria da CNH é obrigatória quando CNH Registro é informado"
            )
        return data


class MilitaryPersonnelListSerializer(serializers.ModelSerializer):
    class Meta:
        model = MilitaryPersonnel
        fields = [
            'id', 'war_name', 'full_name', 'registration_number', 
            'post', 'rank', 'upm', 'situation'
        ]


class MilitaryPersonnelCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = MilitaryPersonnel
        fields = [
            'registration_number', 'war_name', 'full_name', 'cpf', 'birth_date',
            'email', 'gender', 'area', 'upm', 'municipality', 'post', 'rank',
            'inclusion_date'
        ]
        extra_kwargs = {
            'registration_number': {'required': True},
            'war_name': {'required': True},
            'full_name': {'required': True},
            'cpf': {'required': True},
            'birth_date': {'required': True},
            'gender': {'required': True},
            'area': {'required': True},
            'upm': {'required': True},
            'municipality': {'required': True},
            'post': {'required': True},
            'rank': {'required': True},
            'inclusion_date': {'required': True},
        }