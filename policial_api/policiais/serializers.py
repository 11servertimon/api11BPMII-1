# policiais/serializers.py
from rest_framework import serializers
from .models import Policial

class PolicialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Policial
        fields = ['id', 'nome', 'numero_identificacao', 'patente', 'batalhao', 'data_ingresso']

    def validate_numero_identificacao(self, value):
        if Policial.objects.filter(numero_identificacao=value).exists():
            raise serializers.ValidationError("Número de identificação já existe.")
        return value

