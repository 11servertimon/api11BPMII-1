from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from .models import Policial


class PolicialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Policial  # O modelo que estamos serializando
        fields = '__all__'  # Inclui todos os campos do modelo na serialização

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    
    def validate_new_password(self, value):
        validate_password(value)
        return value