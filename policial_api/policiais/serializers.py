from rest_framework import serializers
from .models import Policial
from datetime import date

class PolicialSerializer(serializers.ModelSerializer):
    idade = serializers.SerializerMethodField()
    
    class Meta:
        model = Policial
        fields = '__all__'
        extra_kwargs = {
            'id_ci_pmma': {'required': True},
            'cpf': {'required': True},
            'nascimento': {'required': True},
            'sexo': {'required': True},
            'email': {'required': False},
            'cnh_validade': {'required': False},
        }

    def get_idade(self, obj):
        """Calcula a idade baseada na data de nascimento"""
        today = date.today()
        return today.year - obj.nascimento.year - ((today.month, today.day) < (obj.nascimento.month, obj.nascimento.day))

    def validate_cpf(self, value):
        """Validação do CPF"""
        value = ''.join(filter(str.isdigit, value))  # Remove formatação
        if len(value) != 11:
            raise serializers.ValidationError("CPF deve conter 11 dígitos")
        # Aqui você pode adicionar a validação do dígito verificador se quiser
        return value

    def validate_nascimento(self, value):
        """Validação da data de nascimento"""
        if value > date.today():
            raise serializers.ValidationError("Data de nascimento não pode ser no futuro")
        if (date.today().year - value.year) < 18:
            raise serializers.ValidationError("O militar deve ter pelo menos 18 anos")
        return value

    def validate_cnh_validade(self, value):
        """Validação da validade da CNH"""
        if value and value < date.today():
            raise serializers.ValidationError("CNH está vencida")
        return value

    def validate(self, data):
        """Validações cruzadas"""
        # Exemplo: Verifica se data de promoção é posterior à data de nascimento
        if data.get('data_ultima_promocao') and data['nascimento'] > data['data_ultima_promocao']:
            raise serializers.ValidationError({
                'data_ultima_promocao': "Data de promoção não pode ser anterior ao nascimento"
            })
        return data