from django import forms
from .models import Policial

class PolicialForm(forms.ModelForm):
    class Meta:
        model = Policial
        fields = [
            'ord', 'area', 'upm', 'municipio', 'posto_grad', 'quadro', 'numero_barra',
            'barra', 'nome_guerra', 'nome_completo', 'campo_juncao', 'upm_classificado',
            'upm_servindo', 'situacao', 'atividade', 'destino', 'local', 'comportamento',
            'camiseta', 'gandola', 'calca', 'pe', 'cobertura', 'inclusao', 'data_ultima_promocao',
            'matricula', 'id_ci_pmma', 'cpf', 'nascimento', 'email', 'cnh_registro', 'cnh_validade',
            'categoria', 'te_insc', 'te_zona', 'te_secao', 'banco', 'agencia', 'conta_corrente',
            'tel_celular', 'tel_residencia', 'endereco', 'bairro', 'municipio_end', 'cep', 'altura',
            'peso', 'cutis', 'sangue', 'sexo', 'pai', 'mae', 'naturalidade', 'estado_civil',
            'grau_instrucao', 'curso', 'habilidades', 'idioma', 'pasep', 'ativo'
        ]
