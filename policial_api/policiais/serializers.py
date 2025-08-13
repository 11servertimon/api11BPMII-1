from rest_framework import serializers
from .models import Policial

class PolicialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Policial  # O modelo que estamos serializando
        fields = '__all__'  # Inclui todos os campos do modelo na serialização
