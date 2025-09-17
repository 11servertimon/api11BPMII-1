from django import forms
from django.contrib.auth.models import User

from .models import Policial, UserProfile


class PolicialForm(forms.ModelForm):
    class Meta:
        model = Policial
        fields = "__all__"
        widgets = {
            "ord": forms.NumberInput(attrs={"class": "form-control"}),
            "area": forms.TextInput(attrs={"class": "form-control"}),
            "upm": forms.TextInput(attrs={"class": "form-control"}),
            "municipio": forms.TextInput(attrs={"class": "form-control"}),
            "posto_grad": forms.Select(attrs={"class": "form-control"}),
            "quadro": forms.Select(attrs={"class": "form-control"}),
            "numero_barra": forms.TextInput(attrs={"class": "form-control"}),
            "barra": forms.TextInput(attrs={"class": "form-control"}),
            "nome_guerra": forms.TextInput(attrs={"class": "form-control"}),
            "nome_completo": forms.TextInput(attrs={"class": "form-control"}),
            "campo_juncao": forms.TextInput(
                attrs={"class": "form-control", "readonly": "readonly"}
            ),
            "upm_classificado": forms.Select(attrs={"class": "form-control"}),
            "upm_servindo": forms.TextInput(attrs={"class": "form-control"}),
            "situacao": forms.Select(attrs={"class": "form-control"}),
            "data_de_inicio": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_de_retorno": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "atividade": forms.Select(attrs={"class": "form-control"}),
            "destino": forms.Select(attrs={"class": "form-control"}),
            "local": forms.TextInput(attrs={"class": "form-control"}),
            "comportamento": forms.Select(attrs={"class": "form-control"}),
            "camiseta": forms.Select(attrs={"class": "form-control"}),
            "gandola": forms.TextInput(attrs={"class": "form-control"}),
            "calca": forms.TextInput(attrs={"class": "form-control"}),
            "pe": forms.TextInput(attrs={"class": "form-control"}),
            "cobertura": forms.TextInput(attrs={"class": "form-control"}),
            "inclusao": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            # 'data_ultima_promocao': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            # Adicione estes campos na seção widgets do Meta class
            "data_promocao_cabo": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_3_sargento": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_2_sargento": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_1_sargento": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_subtenente": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_2_tenente": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_1_tenente": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_capitao": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_major": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_tenente_coronel": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "data_promocao_coronel": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "matricula": forms.TextInput(attrs={"class": "form-control"}),
            "id_ci_pmma": forms.TextInput(attrs={"class": "form-control"}),
            "cpf": forms.TextInput(attrs={"class": "form-control"}),
            "nascimento": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "cnh_registro": forms.TextInput(attrs={"class": "form-control"}),
            "cnh_validade": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "categoria": forms.TextInput(attrs={"class": "form-control"}),
            "te_insc": forms.TextInput(attrs={"class": "form-control"}),
            "te_zona": forms.TextInput(attrs={"class": "form-control"}),
            "te_secao": forms.TextInput(attrs={"class": "form-control"}),
            "banco": forms.TextInput(attrs={"class": "form-control"}),
            "agencia": forms.TextInput(attrs={"class": "form-control"}),
            "conta_corrente": forms.TextInput(attrs={"class": "form-control"}),
            "tel_celular": forms.TextInput(attrs={"class": "form-control"}),
            "tel_residencia": forms.TextInput(attrs={"class": "form-control"}),
            "endereco": forms.TextInput(attrs={"class": "form-control"}),
            "bairro": forms.TextInput(attrs={"class": "form-control"}),
            "municipio_end": forms.TextInput(attrs={"class": "form-control"}),
            "cep": forms.TextInput(attrs={"class": "form-control"}),
            "altura": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01"}
            ),
            "peso": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "cutis": forms.Select(attrs={"class": "form-control"}),
            "sangue": forms.Select(attrs={"class": "form-control"}),
            "sexo": forms.Select(attrs={"class": "form-control"}),
            "pai": forms.TextInput(attrs={"class": "form-control"}),
            "mae": forms.TextInput(attrs={"class": "form-control"}),
            "naturalidade": forms.TextInput(attrs={"class": "form-control"}),
            "estado_civil": forms.Select(attrs={"class": "form-control"}),
            "grau_instrucao": forms.TextInput(attrs={"class": "form-control"}),
            "curso": forms.TextInput(attrs={"class": "form-control"}),
            "habilidades": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "idioma": forms.TextInput(attrs={"class": "form-control"}),
            "pasep": forms.TextInput(attrs={"class": "form-control"}),
            "ativo": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    # Definindo as choices para os campos que as possuem
    POSTO_GRADUACAO_CHOICES = [
        ("", "---------"),
        ("SD", "SD"),  # Soldado
        ("CB", "CB"),  # Cabo
        ("SGT1", "1º SGT"),  # Sargento 1º
        ("SGT2", "2º SGT"),  # Sargento 2º
        ("SGT3", "3º SGT"),  # Sargento 3º
        ("TEN1", "1º TEN"),  # Tenente 1º
        ("TEN2", "2º TEN"),  # Tenente 2º
        ("CAP", "CAP"),  # Capitão
        ("MAJ", "MAJ"),  # Major
        ("TC", "TC"),  # Tenente-Coronel
        ("CEL", "CEL"),  # Coronel
    ]

    QUADRO_CHOICES = [
        ("", "---------"),
        ("QOPM", "QOPM"),  # Quadro de Oficiais da Polícia Militar
        ("QPMP-0", "QPMP - 0"),  # Quadro de Praças da Polícia Militar - 0
        ("QPMP-1", "QPMP - 1"),  # Quadro de Praças da Polícia Militar - 1
        ("QPMP-2", "QPMP - 2"),  # Quadro de Praças da Polícia Militar - 2
        ("QPMP-3", "QPMP - 3"),  # Quadro de Praças da Polícia Militar - 3
        ("QPMP-4", "QPMP - 4"),  # Quadro de Praças da Polícia Militar - 4
        ("QPMP-5", "QPMP - 5"),  # Quadro de Praças da Polícia Militar - 5
        ("QPMP-6", "QPMP - 6"),  # Quadro de Praças da Polícia Militar - 6
    ]

    UPM_CLASSIFICADO_CHOICE = [
        ("", "---------"),
        ("11º BPM", "11º BPM"),
        ("1ª CIA/11º BPM", "1ª CIA/11º BPM"),
        ("2ª CIA/11º BPM", "2ª CIA/11º BPM"),
        ("3ª CIA/11º BPM", "3ª CIA/11º BPM"),
        ("4ª CIA/11º BPM", "4ª CIA/11º BPM"),
    ]

    SITUACAO_CHOICES = [
        ("", "---------"),
        ("DISPONIVEL", "DISPONÍVEL"),
        ("EM_SERVICO", "EM SERVIÇO"),
        ("AFASTADO_LICENCA_MEDICA", "AFASTADO POR LICENÇA MÉDICA"),
        ("EM_FERIAS", "EM FÉRIAS"),
        ("EM_TREINAMENTO", "EM TREINAMENTO"),
        ("EM_SERVICO_EXTERNO", "EM SERVIÇO EXTERNO"),
        ("AFASTADO_POR_MOTIVOS_PESSOAIS", "AFASTADO POR MOTIVOS PESSOAIS"),
        ("AFASTADO_ADMINISTRATIVO", "AFASTADO ADMINISTRATIVAMENTE"),
        ("TRANSFERIDO", "TRANSFERIDO"),
        ("LICENCIADO", "LICENCIADO"),
        ("EXONERADO", "EXONERADO"),
        ("APOSENTADO", "APOSENTADO"),
        ("BAIXA_DEFINITIVA", "BAIXA DEFINITIVA"),
        ("EM_ACAO_SERVICO", "EM AÇÃO DE SERVIÇO"),
        ("INDISPONIVEL", "INDISPONÍVEL"),
        ("EM_MISSAO_ESPECIAL", "EM MISSÃO ESPECIAL"),
        ("SUSPENSO", "SUSPENSO"),
        ("REINTEGRACAO", "EM REINTEGRAÇÃO"),
        ("ESTAGIO_PROBATORIO", "EM ESTÁGIO PROBATÓRIO"),
        ("REFORMADO", "REFORMADO"),
    ]

    ATIVIDADE_CHOICE = [
        ("", "---------"),
        ("FIM", "FIM"),
        ("MEIO", "MEIO"),
        ("MEIO/FIM", "MEIO/FIM"),
    ]

    DESTINO_CHOICES = [
        ("", "---------"),
        ("SEDE", "SEDE"),
        ("3ª CIA", "3ª CIA"),
        ("4ª CIA", "4ª CIA"),
        ("COMANDANTE", "COMANDANTE"),
        ("SUBCOMANDANTE", "SUBCOMANDANTE"),
        ("PROERD", "PROERD"),
    ]

    COMPORTAMENTO_CHOICE = [
        ("", "---------"),
        ("MAU", "MAU"),
        ("BOM", "BOM"),
        ("ÓTIMO", "ÓTIMO"),
        ("EXCEPCIONAL", "EXCEPCIONAL"),
    ]

    CAMISETA_CHOICE = [
        ("", "---------"),
        ("P", "P"),
        ("M", "M"),
        ("G", "G"),
        ("GG", "GG"),
        ("XG", "XG"),
    ]

    CUTIS_CHOICES = [
        ("", "---------"),
        ("BRANCO", "BRANCO"),
        ("MORENO", "MORENO"),
        ("NEGRO", "NEGRO"),
        ("INDIO", "INDIO"),
        ("PARDO", "PARDO"),
    ]

    SANGUE_CHOICES = [
        ("", "---------"),
        ("A_POSITIVO", "A+"),
        ("A_NEGATIVO", "A-"),
        ("B_POSITIVO", "B+"),
        ("B_NEGATIVO", "B-"),
        ("AB_POSITIVO", "AB+"),
        ("AB_NEGATIVO", "AB-"),
        ("O_POSITIVO", "O+"),
        ("O_NEGATIVO", "O-"),
    ]

    SEXO_CHOICES = [
        ("", "---------"),
        ("M", "M"),  # Masculino
        ("F", "F"),  # Feminino
        ("O", "O"),  # Outro
    ]

    ESTADO_CIVIL_CHOICES = [
        ("", "---------"),
        ("SOLTEIRO", "SOLTEIRO"),
        ("CASADO", "CASADO"),
        ("DIVORCIADO", "DIVORCIADO"),
        ("VIUVO", "VIÚVO"),
        ("UNIAO_ESTAVEL", "UNIÃO ESTÁVEL"),
    ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Aplicando as choices aos campos correspondentes
        self.fields["posto_grad"].choices = self.POSTO_GRADUACAO_CHOICES
        self.fields["quadro"].choices = self.QUADRO_CHOICES
        self.fields["upm_classificado"].choices = self.UPM_CLASSIFICADO_CHOICE
        self.fields["situacao"].choices = self.SITUACAO_CHOICES
        self.fields["atividade"].choices = self.ATIVIDADE_CHOICE
        self.fields["destino"].choices = self.DESTINO_CHOICES
        self.fields["comportamento"].choices = self.COMPORTAMENTO_CHOICE
        self.fields["camiseta"].choices = self.CAMISETA_CHOICE
        self.fields["cutis"].choices = self.CUTIS_CHOICES
        self.fields["sangue"].choices = self.SANGUE_CHOICES
        self.fields["sexo"].choices = self.SEXO_CHOICES
        self.fields["estado_civil"].choices = self.ESTADO_CIVIL_CHOICES


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "is_active"]
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control"}),
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["must_change_password"]
        widgets = {
            "must_change_password": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
        }
