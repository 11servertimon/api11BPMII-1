# from django.contrib.auth.models import User
# from django.db import models
# from django.db.models.signals import pre_save
# from django.dispatch import receiver

# class Policial(models.Model):


#     POSTO_GRADUACAO_CHOICES = [
#         ('SD', 'SD'),  # Soldado
#         ('CB', 'CB'),  # Cabo
#         ('SGT1', '1º SGT'),  # Sargento 1º
#         ('SGT2', '2º SGT'),  # Sargento 2º
#         ('SGT3', '3º SGT'),  # Sargento 3º
#         ('TEN1', '1º TEN'),  # Tenente 1º
#         ('TEN2', '2º TEN'),  # Tenente 2º
#         ('CAP', 'CAP'),  # Capitão
#         ('MAJ', 'MAJ'),  # Major
#         ('TC', 'TC'),  # Tenente-Coronel
#         ('CEL', 'CEL'),  # Coronel
#     ]

#     QUADRO_CHOICES = [
#         ('QOPM', 'QOPM'),  # Quadro de Oficiais da Polícia Militar
#         ('QPMP-0', 'QPMP - 0'),  # Quadro de Praças da Polícia Militar - 0
#         ('QPMP-1', 'QPMP - 1'),  # Quadro de Praças da Polícia Militar - 1
#         ('QPMP-2', 'QPMP - 2'),  # Quadro de Praças da Polícia Militar - 2
#         ('QPMP-3', 'QPMP - 3'),  # Quadro de Praças da Polícia Militar - 3
#         ('QPMP-4', 'QPMP - 4'),  # Quadro de Praças da Polícia Militar - 4
#         ('QPMP-5', 'QPMP - 5'),  # Quadro de Praças da Polícia Militar - 5
#         ('QPMP-6', 'QPMP - 6'),  # Quadro de Praças da Polícia Militar - 6
#     ]

#     UPM_CLASSIFICADO_CHOICE = [
#         ('11º BPM', '11º BPM'),
#         ('1ª CIA/11º BPM', '1ª CIA/11º BPM'),
#         ('2ª CIA/11º BPM', '2ª CIA/11º BPM'),
#         ('3ª CIA/11º BPM', '3ª CIA/11º BPM'),
#         ('4ª CIA/11º BPM', '4ª CIA/11º BPM'),
#     ]

#     SITUACAO_CHOICES = [
#         ('DISPONIVEL', 'DISPONÍVEL'),
#         ('EM_SERVICO', 'EM SERVIÇO'),
#         ('AFASTADO_LICENCA_MEDICA', 'AFASTADO POR LICENÇA MÉDICA'),
#         ('EM_FERIAS', 'EM FÉRIAS'),
#         ('EM_TREINAMENTO', 'EM TREINAMENTO'),
#         ('EM_SERVICO_EXTERNO', 'EM SERVIÇO EXTERNO'),
#         ('AFASTADO_POR_MOTIVOS_PESSOAIS', 'AFASTADO POR MOTIVOS PESSOAIS'),
#         ('AFASTADO_ADMINISTRATIVO', 'AFASTADO ADMINISTRATIVAMENTE'),
#         ('TRANSFERIDO', 'TRANSFERIDO'),
#         ('LICENCIADO', 'LICENCIADO'),
#         ('EXONERADO', 'EXONERADO'),
#         ('APOSENTADO', 'APOSENTADO'),
#         ('BAIXA_DEFINITIVA', 'BAIXA DEFINITIVA'),
#         ('EM_ACAO_SERVICO', 'EM AÇÃO DE SERVIÇO'),
#         ('INDISPONIVEL', 'INDISPONÍVEL'),
#         ('EM_MISSAO_ESPECIAL', 'EM MISSÃO ESPECIAL'),
#         ('SUSPENSO', 'SUSPENSO'),
#         ('REINTEGRACAO', 'EM REINTEGRAÇÃO'),
#         ('ESTAGIO_PROBATORIO', 'EM ESTÁGIO PROBATÓRIO'),
#         ('REFORMADO', 'REFORMADO'),
#     ]

#     ATIVIDADE_CHOICE = [
#         ('FIM', 'FIM'),
#         ('MEIO', 'MEIO'),
#         ('MEIO/FIM', 'MEIO/FIM'),
#     ]

#     DESTINO_CHOICES = [
#         ('SEDE', 'SEDE'),
#         ('3ª CIA', '3ª CIA'),
#         ('4ª CIA', '4ª CIA'),
#         ('COMANDANTE', 'COMANDANTE'),
#         ('SUBCOMANDANTE', 'SUBCOMANDANTE'), 
#         ('PROERD','PROERD'),
#     ]

#     LOCAL_CHOICES = [
#         ('SEDE', 'SEDE'),
#         ('MATÕES', 'MATÕES'),
#         ('PARNARAMA', 'PARNARAMA'),
#     ]

#     COMPORTAMENTO_CHOICE = [
#         ('MAU', 'MAU'),
#         ('BOM', 'BOM'),
#         ('ÓTIMO', 'ÓTIMO'),
#         ('EXCEPCIONAL', 'EXCEPCIONAL'),
#     ]

#     CAMISETA_CHOICE = [
#         ('P', 'P'),
#         ('M', 'M'),
#         ('G', 'G'),
#         ('GG', 'GG'),
#         ('XG', 'XG'),
#     ]

#     CUTIS_CHOICES = [
#         ('BRANCO', 'BRANCO'),
#         ('MORENO', 'MORENO'),
#         ('NEGRO', 'NEGRO'),
#         ('INDIO', 'INDIO'),  # "Índio" em maiúsculo
#         ('PARDO', 'PARDO'),
#     ]

#     SANGUE_CHOICES = [
#         ('A_POSITIVO', 'A+'),
#         ('A_NEGATIVO', 'A-'),
#         ('B_POSITIVO', 'B+'),
#         ('B_NEGATIVO', 'B-'),
#         ('AB_POSITIVO', 'AB+'),
#         ('AB_NEGATIVO', 'AB-'),
#         ('O_POSITIVO', 'O+'),
#         ('O_NEGATIVO', 'O-'),
#     ]

#     SEXO_CHOICES = [
#         ('M', 'M'),  # Masculino
#         ('F', 'F'),  # Feminino
#         ('O', 'O'),  # Outro
#     ]

#     ESTADO_CIVIL_CHOICES = [
#         ('SOLTEIRO', 'SOLTEIRO'),
#         ('CASADO', 'CASADO'),
#         ('DIVORCIADO', 'DIVORCIADO'),
#         ('VIUVO', 'VIÚVO'),
#         ('UNIAO_ESTAVEL', 'UNIÃO ESTÁVEL'),
#     ]



#     ord = models.IntegerField(verbose_name="Ordem", null=True, blank=True)
#     area = models.CharField(max_length=150, verbose_name="Área", null=True, blank=True)
#     upm = models.CharField(max_length=150, verbose_name="UPM", null=True, blank=True)
#     municipio = models.CharField(max_length=150, verbose_name="Município", null=True, blank=True)
#     posto_grad = models.CharField(max_length=150, verbose_name="Posto/Graduação", null=True, blank=True, choices=POSTO_GRADUACAO_CHOICES)
#     quadro = models.CharField(max_length=150, verbose_name="Quadro", null=True, blank=True, choices=QUADRO_CHOICES)
#     numero_barra = models.CharField(max_length=150, verbose_name="Número", null=True, blank=True)
#     barra = models.CharField(max_length=150, verbose_name="Barra", null=True, blank=True)
#     nome_guerra = models.CharField(max_length=150, verbose_name="Nome de Guerra", null=True, blank=True)
#     nome_completo = models.CharField(max_length=150, verbose_name="Nome Completo", null=True, blank=True)
#     campo_juncao = models.CharField(max_length=300, verbose_name="Campo de Junção", null=True, blank=True)
#     upm_classificado = models.CharField(max_length=150, verbose_name="UPM Classificado", null=True, blank=True, choices=UPM_CLASSIFICADO_CHOICE)
#     upm_servindo = models.CharField(max_length=150, verbose_name="UPM Servindo", null=True, blank=True)
#     situacao = models.CharField(max_length=150, verbose_name="Situação", null=True, blank=True, choices=SITUACAO_CHOICES)
#     atividade = models.CharField(max_length=150, verbose_name="Atividade", null=True, blank=True, choices=ATIVIDADE_CHOICE)
#     destino = models.CharField(max_length=150, verbose_name="Destino", null=True, blank=True, choices=DESTINO_CHOICES)
#     local = models.CharField(max_length=150, verbose_name="Local", null=True, blank=True)
#     comportamento = models.CharField(max_length=150, verbose_name="Comportamento", null=True, blank=True, choices=COMPORTAMENTO_CHOICE)
#     camiseta = models.CharField(max_length=150, verbose_name="Camisérmica", null=True, blank=True, choices=CAMISETA_CHOICE)
#     gandola = models.CharField(max_length=150, verbose_name="Gandola", null=True, blank=True)
#     calca = models.CharField(max_length=150, verbose_name="Calça", null=True, blank=True)
#     pe = models.CharField(max_length=150, verbose_name="Pé", null=True, blank=True)
#     cobertura = models.CharField(max_length=150, verbose_name="Cobertura", null=True, blank=True)
#     inclusao = models.DateField(verbose_name="Data de Inclusão", null=True, blank=True)
#     data_ultima_promocao = models.DateField(verbose_name="Data Última Promoção", null=True, blank=True)
#     matricula = models.CharField(max_length=150, verbose_name="Matrícula", null=True, blank=True)
#     id_ci_pmma = models.CharField(max_length=150, verbose_name="ID CI PMMA", null=True, blank=True)
#     cpf = models.CharField(max_length=150, verbose_name="CPF", null=True, blank=True)
#     nascimento = models.DateField(verbose_name="Data de Nascimento", null=True, blank=True)
#     email = models.EmailField(verbose_name="E-mail", blank=True, null=True)
#     cnh_registro = models.CharField(max_length=150, verbose_name="CNH Registro", blank=True, null=True)
#     cnh_validade = models.DateField(verbose_name="CNH Validade", null=True, blank=True)
#     categoria = models.CharField(max_length=150, verbose_name="Categoria", blank=True, null=True)
#     te_insc = models.CharField(max_length=150, verbose_name="Título Eleitor Inscrição", blank=True, null=True)
#     te_zona = models.CharField(max_length=150, verbose_name="Título Eleitor Zona", blank=True, null=True)
#     te_secao = models.CharField(max_length=150, verbose_name="Título Eleitor Seção", blank=True, null=True)
#     banco = models.CharField(max_length=150, verbose_name="Banco", blank=True, null=True)
#     agencia = models.CharField(max_length=150, verbose_name="Agência", blank=True, null=True)
#     conta_corrente = models.CharField(max_length=150, verbose_name="Conta Corrente", blank=True, null=True)
#     tel_celular = models.CharField(max_length=150, verbose_name="Telefone Celular", blank=True, null=True)
#     tel_residencia = models.CharField(max_length=150, verbose_name="Telefone Residência", blank=True, null=True)
#     endereco = models.CharField(max_length=150, verbose_name="Endereço", blank=True, null=True)
#     bairro = models.CharField(max_length=150, verbose_name="Bairro", blank=True, null=True)
#     municipio_end = models.CharField(max_length=150, verbose_name="Município Endereço", blank=True, null=True)
#     cep = models.CharField(max_length=150, verbose_name="CEP", blank=True, null=True)
#     altura = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Altura", null=True, blank=True)
#     peso = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Peso", null=True, blank=True)
#     cutis = models.CharField(max_length=150, verbose_name="Cútis", blank=True, null=True, choices=CUTIS_CHOICES)
#     sangue = models.CharField(max_length=150, verbose_name="Tipo Sanguíneo", blank=True, null=True, choices=SANGUE_CHOICES)
#     sexo = models.CharField(max_length=1, choices=SEXO_CHOICES, verbose_name="Sexo", null=True, blank=True)
#     pai = models.CharField(max_length=150, verbose_name="Nome do Pai", blank=True, null=True)
#     mae = models.CharField(max_length=150, verbose_name="Nome da Mãe", blank=True, null=True)
#     naturalidade = models.CharField(max_length=150, verbose_name="Naturalidade", blank=True, null=True)
#     estado_civil = models.CharField(max_length=150, verbose_name="Estado Civil", blank=True, null=True, choices=ESTADO_CIVIL_CHOICES)
#     grau_instrucao = models.CharField(max_length=150, verbose_name="Grau de Instrução", blank=True, null=True)
#     curso = models.CharField(max_length=150, verbose_name="Curso", blank=True, null=True)
#     habilidades = models.TextField(verbose_name="Habilidades", blank=True, null=True)
#     idioma = models.CharField(max_length=150, verbose_name="Idioma", blank=True, null=True)
#     pasep = models.CharField(max_length=150, verbose_name="PASEP", blank=True, null=True)
#     ativo = models.BooleanField(default=True, verbose_name="Ativo", null=True, blank=True)

#     def __str__(self):
#         return self.campo_juncao

#     class Meta:
#         verbose_name = "Militar"
#         verbose_name_plural = "Militares"

# # Signal para atualizar o campo de junção antes de salvar a instância
# @receiver(pre_save, sender=Policial)
# def atualizar_campo_juncao(sender, instance, **kwargs):
#     instance.campo_juncao = f"{instance.posto_grad} {instance.quadro} {instance.numero_barra}/{instance.barra} {instance.nome_guerra}"

# class UserProfile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     must_change_password = models.BooleanField(default=True)
    
#     def __str__(self):
#         return f"Perfil de {self.user.username}"
    
# from django.db.models.signals import post_save
# from django.dispatch import receiver

# @receiver(post_save, sender=User)
# def create_user_profile(sender, instance, created, **kwargs):
#     if created:
#         UserProfile.objects.create(user=instance)


from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.core.exceptions import ValidationError


class Policial(models.Model):


    POSTO_GRADUACAO_CHOICES = [
        ('SD', 'SD'),  # Soldado
        ('CB', 'CB'),  # Cabo
        ('SGT1', '1º SGT'),  # Sargento 1º
        ('SGT2', '2º SGT'),  # Sargento 2º
        ('SGT3', '3º SGT'),  # Sargento 3º
        ('SUB TEN', 'SUBTEN'),  # Subtenente
        ('TEN1', '1º TEN'),  # Tenente 1º
        ('TEN2', '2º TEN'),  # Tenente 2º
        ('CAP', 'CAP'),  # Capitão
        ('MAJ', 'MAJ'),  # Major
        ('TC', 'TC'),  # Tenente-Coronel
        ('CEL', 'CEL'),  # Coronel
    ]

    QUADRO_CHOICES = [
        ('QOPM', 'QOPM'),  # Quadro de Oficiais da Polícia Militar
        ('QPMP-0', 'QPMP - 0'),  # Quadro de Praças da Polícia Militar - 0
        ('QPMP-1', 'QPMP - 1'),  # Quadro de Praças da Polícia Militar - 1
        ('QPMP-2', 'QPMP - 2'),  # Quadro de Praças da Polícia Militar - 2
        ('QPMP-3', 'QPMP - 3'),  # Quadro de Praças da Polícia Militar - 3
        ('QPMP-4', 'QPMP - 4'),  # Quadro de Praças da Polícia Militar - 4
        ('QPMP-5', 'QPMP - 5'),  # Quadro de Praças da Polícia Militar - 5
        ('QPMP-6', 'QPMP - 6'),  # Quadro de Praças da Polícia Militar - 6
    ]

    UPM_CLASSIFICADO_CHOICE = [
        ('11º BPM', '11º BPM'),
        ('1ª CIA/11º BPM', '1ª CIA/11º BPM'),
        ('2ª CIA/11º BPM', '2ª CIA/11º BPM'),
        ('3ª CIA/11º BPM', '3ª CIA/11º BPM'),
        ('4ª CIA/11º BPM', '4ª CIA/11º BPM'),
    ]

    SITUACAO_CHOICES = [
        ('DISPONIVEL', 'DISPONÍVEL'),
        ('EM_SERVICO', 'EM SERVIÇO'),
        ('AFASTADO_LICENCA_MEDICA', 'AFASTADO POR LICENÇA MÉDICA'),
        ('EM_FERIAS', 'EM FÉRIAS'),
        ('EM_TREINAMENTO', 'EM TREINAMENTO'),
        ('EM_SERVICO_EXTERNO', 'EM SERVIÇO EXTERNO'),
        ('AFASTADO_POR_MOTIVOS_PESSOAIS', 'AFASTADO POR MOTIVOS PESSOAIS'),
        ('AFASTADO_ADMINISTRATIVO', 'AFASTADO ADMINISTRATIVAMENTE'),
        ('TRANSFERIDO', 'TRANSFERIDO'),
        ('LICENCIADO', 'LICENCIADO'),
        ('EXONERADO', 'EXONERADO'),
        ('APOSENTADO', 'APOSENTADO'),
        ('BAIXA_DEFINITIVA', 'BAIXA DEFINITIVA'),
        ('EM_ACAO_SERVICO', 'EM AÇÃO DE SERVIÇO'),
        ('INDISPONIVEL', 'INDISPONÍVEL'),
        ('EM_MISSAO_ESPECIAL', 'EM MISSÃO ESPECIAL'),
        ('SUSPENSO', 'SUSPENSO'),
        ('REINTEGRACAO', 'EM REINTEGRAÇÃO'),
        ('ESTAGIO_PROBATORIO', 'EM ESTÁGIO PROBATÓRIO'),
        ('REFORMADO', 'REFORMADO'),
    ]

    ATIVIDADE_CHOICE = [
        ('FIM', 'FIM'),
        ('MEIO', 'MEIO'),
        ('MEIO/FIM', 'MEIO/FIM'),
    ]

    DESTINO_CHOICES = [
        ('SEDE', 'SEDE'),
        ('3ª CIA', '3ª CIA'),
        ('4ª CIA', '4ª CIA'),
        ('COMANDANTE', 'COMANDANTE'),
        ('SUBCOMANDANTE', 'SUBCOMANDANTE'), 
        ('PROERD','PROERD'),
    ]

    LOCAL_CHOICES = [
        ('SEDE', 'SEDE'),
        ('MATÕES', 'MATÕES'),
        ('PARNARAMA', 'PARNARAMA'),
    ]

    COMPORTAMENTO_CHOICE = [
        ('MAU', 'MAU'),
        ('BOM', 'BOM'),
        ('ÓTIMO', 'ÓTIMO'),
        ('EXCEPCIONAL', 'EXCEPCIONAL'),
    ]

    CAMISETA_CHOICE = [
        ('P', 'P'),
        ('M', 'M'),
        ('G', 'G'),
        ('GG', 'GG'),
        ('XG', 'XG'),
    ]

    CUTIS_CHOICES = [
        ('BRANCO', 'BRANCO'),
        ('MORENO', 'MORENO'),
        ('NEGRO', 'NEGRO'),
        ('INDIO', 'INDIO'),  # "Índio" em maiúsculo
        ('PARDO', 'PARDO'),
    ]

    SANGUE_CHOICES = [
        ('A_POSITIVO', 'A+'),
        ('A_NEGATIVO', 'A-'),
        ('B_POSITIVO', 'B+'),
        ('B_NEGATIVO', 'B-'),
        ('AB_POSITIVO', 'AB+'),
        ('AB_NEGATIVO', 'AB-'),
        ('O_POSITIVO', 'O+'),
        ('O_NEGATIVO', 'O-'),
    ]

    SEXO_CHOICES = [
        ('M', 'M'),  # Masculino
        ('F', 'F'),  # Feminino
        ('O', 'O'),  # Outro
    ]

    ESTADO_CIVIL_CHOICES = [
        ('SOLTEIRO', 'SOLTEIRO'),
        ('CASADO', 'CASADO'),
        ('DIVORCIADO', 'DIVORCIADO'),
        ('VIUVO', 'VIÚVO'),
        ('UNIAO_ESTAVEL', 'UNIÃO ESTÁVEL'),
    ]
    
    # Campos existentes...
    # ord = models.IntegerField(verbose_name="Ordem", null=True, blank=True)
    area = models.CharField(max_length=150, verbose_name="Área", null=True, blank=True)
    upm = models.CharField(max_length=150, verbose_name="UPM", null=True, blank=True)
    municipio = models.CharField(max_length=150, verbose_name="Município", null=True, blank=True)
    posto_grad = models.CharField(max_length=150, verbose_name="Posto/Graduação", null=True, blank=True, choices=POSTO_GRADUACAO_CHOICES)
    quadro = models.CharField(max_length=150, verbose_name="Quadro", null=True, blank=True, choices=QUADRO_CHOICES)
    numero_barra = models.CharField(max_length=150, verbose_name="Número", null=True, blank=True)
    barra = models.CharField(max_length=150, verbose_name="Barra", null=True, blank=True)
    nome_guerra = models.CharField(max_length=150, verbose_name="Nome de Guerra", null=True, blank=True)
    nome_completo = models.CharField(max_length=150, verbose_name="Nome Completo", null=True, blank=True)
    campo_juncao = models.CharField(max_length=300, verbose_name="Campo de Junção", null=True, blank=True)
    upm_classificado = models.CharField(max_length=150, verbose_name="UPM Classificado", null=True, blank=True, choices=UPM_CLASSIFICADO_CHOICE)
    upm_servindo = models.CharField(max_length=150, verbose_name="UPM Servindo", null=True, blank=True)
    situacao = models.CharField(max_length=150, verbose_name="Situação", null=True, blank=True, choices=SITUACAO_CHOICES)
    atividade = models.CharField(max_length=150, verbose_name="Atividade", null=True, blank=True, choices=ATIVIDADE_CHOICE)
    destino = models.CharField(max_length=150, verbose_name="Destino", null=True, blank=True, choices=DESTINO_CHOICES)
    local = models.CharField(max_length=150, verbose_name="Local", null=True, blank=True)
    comportamento = models.CharField(max_length=150, verbose_name="Comportamento", null=True, blank=True, choices=COMPORTAMENTO_CHOICE)
    camiseta = models.CharField(max_length=150, verbose_name="Camiseta", null=True, blank=True, choices=CAMISETA_CHOICE)
    gandola = models.CharField(max_length=150, verbose_name="Gandola", null=True, blank=True)
    calca = models.CharField(max_length=150, verbose_name="Calça", null=True, blank=True)
    pe = models.CharField(max_length=150, verbose_name="Pé", null=True, blank=True)
    cobertura = models.CharField(max_length=150, verbose_name="Cobertura", null=True, blank=True)
    inclusao = models.DateField(verbose_name="Data de Inclusão", null=True, blank=True)
    
    # NOVOS CAMPOS DE DATAS DE PROMOÇÃO (em ordem hierárquica)
    # Praças
    data_promocao_cabo = models.DateField(
        verbose_name="Data de Promoção a Cabo", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de Cabo"
    )
    data_promocao_3_sargento = models.DateField(
        verbose_name="Data de Promoção a 3º Sargento", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de 3º Sargento"
    )
    data_promocao_2_sargento = models.DateField(
        verbose_name="Data de Promoção a 2º Sargento", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de 2º Sargento"
    )
    data_promocao_1_sargento = models.DateField(
        verbose_name="Data de Promoção a 1º Sargento", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de 1º Sargento"
    )
    data_promocao_subtenente = models.DateField(
        verbose_name="Data de Promoção a Subtenente", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de Subtenente"
    )
    
    # Oficiais
    data_promocao_2_tenente = models.DateField(
        verbose_name="Data de Promoção a 2º Tenente", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de 2º Tenente"
    )
    data_promocao_1_tenente = models.DateField(
        verbose_name="Data de Promoção a 1º Tenente", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de 1º Tenente"
    )
    data_promocao_capitao = models.DateField(
        verbose_name="Data de Promoção a Capitão", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de Capitão"
    )
    data_promocao_major = models.DateField(
        verbose_name="Data de Promoção a Major", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de Major"
    )
    data_promocao_tenente_coronel = models.DateField(
        verbose_name="Data de Promoção a Tenente-Coronel", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de Tenente-Coronel"
    )
    data_promocao_coronel = models.DateField(
        verbose_name="Data de Promoção a Coronel", 
        null=True, 
        blank=True,
        help_text="Data em que foi promovido à patente de Coronel"
    )
    
    # [Restante dos campos existentes...]
    matricula = models.CharField(max_length=150, verbose_name="Matrícula", null=True, blank=True)
    id_ci_pmma = models.CharField(max_length=150, verbose_name="ID CI PMMA", null=True, blank=True)
    cpf = models.CharField(max_length=150, verbose_name="CPF", null=True, blank=True)
    nascimento = models.DateField(verbose_name="Data de Nascimento", null=True, blank=True)
    email = models.EmailField(verbose_name="E-mail", blank=True, null=True)
    cnh_registro = models.CharField(max_length=150, verbose_name="CNH Registro", blank=True, null=True)
    cnh_validade = models.DateField(verbose_name="CNH Validade", null=True, blank=True)
    categoria = models.CharField(max_length=150, verbose_name="Categoria", blank=True, null=True)
    te_insc = models.CharField(max_length=150, verbose_name="Título Eleitor Inscrição", blank=True, null=True)
    te_zona = models.CharField(max_length=150, verbose_name="Título Eleitor Zona", blank=True, null=True)
    te_secao = models.CharField(max_length=150, verbose_name="Título Eleitor Seção", blank=True, null=True)
    banco = models.CharField(max_length=150, verbose_name="Banco", blank=True, null=True)
    agencia = models.CharField(max_length=150, verbose_name="Agência", blank=True, null=True)
    conta_corrente = models.CharField(max_length=150, verbose_name="Conta Corrente", blank=True, null=True)
    tel_celular = models.CharField(max_length=150, verbose_name="Telefone Celular", blank=True, null=True)
    tel_residencia = models.CharField(max_length=150, verbose_name="Telefone Residência", blank=True, null=True)
    endereco = models.CharField(max_length=150, verbose_name="Endereço", blank=True, null=True)
    bairro = models.CharField(max_length=150, verbose_name="Bairro", blank=True, null=True)
    municipio_end = models.CharField(max_length=150, verbose_name="Município Endereço", blank=True, null=True)
    cep = models.CharField(max_length=150, verbose_name="CEP", blank=True, null=True)
    altura = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Altura", null=True, blank=True)
    peso = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Peso", null=True, blank=True)
    cutis = models.CharField(max_length=150, verbose_name="Cútis", blank=True, null=True, choices=CUTIS_CHOICES)
    sangue = models.CharField(max_length=150, verbose_name="Tipo Sanguíneo", blank=True, null=True, choices=SANGUE_CHOICES)
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES, verbose_name="Sexo", null=True, blank=True)
    pai = models.CharField(max_length=150, verbose_name="Nome do Pai", blank=True, null=True)
    mae = models.CharField(max_length=150, verbose_name="Nome da Mãe", blank=True, null=True)
    naturalidade = models.CharField(max_length=150, verbose_name="Naturalidade", blank=True, null=True)
    estado_civil = models.CharField(max_length=150, verbose_name="Estado Civil", blank=True, null=True, choices=ESTADO_CIVIL_CHOICES)
    grau_instrucao = models.CharField(max_length=150, verbose_name="Grau de Instrução", blank=True, null=True)
    curso = models.CharField(max_length=150, verbose_name="Curso", blank=True, null=True)
    habilidades = models.TextField(verbose_name="Habilidades", blank=True, null=True)
    idioma = models.CharField(max_length=150, verbose_name="Idioma", blank=True, null=True)
    pasep = models.CharField(max_length=150, verbose_name="PASEP", blank=True, null=True)
    ativo = models.BooleanField(default=True, verbose_name="Ativo", null=True, blank=True)

    def clean(self):
        """
        Validação personalizada para garantir consistência nas datas de promoção
        """
        super().clean()
        
        # Lista de campos de promoção em ordem hierárquica
        promocoes_ordem = [
            'data_promocao_cabo',
            'data_promocao_3_sargento', 
            'data_promocao_2_sargento',
            'data_promocao_1_sargento',
            'data_promocao_subtenente',
            'data_promocao_2_tenente',
            'data_promocao_1_tenente',
            'data_promocao_capitao',
            'data_promocao_major',
            'data_promocao_tenente_coronel',
            'data_promocao_coronel'
        ]
        
        # Verifica se as datas estão em ordem cronológica
        datas_preenchidas = []
        for campo in promocoes_ordem:
            data = getattr(self, campo)
            if data:
                datas_preenchidas.append((campo, data))
        
        for i in range(1, len(datas_preenchidas)):
            campo_atual, data_atual = datas_preenchidas[i]
            campo_anterior, data_anterior = datas_preenchidas[i-1]
            
            if data_atual < data_anterior:
                raise ValidationError(
                    f"A data de {self._meta.get_field(campo_atual).verbose_name} "
                    f"({data_atual}) não pode ser anterior à data de "
                    f"{self._meta.get_field(campo_anterior).verbose_name} ({data_anterior})"
                )

    def __str__(self):
        return self.campo_juncao or f"{self.nome_guerra} - {self.posto_grad}"

    class Meta:
        verbose_name = "Militar"
        verbose_name_plural = "Militares"
        indexes = [
            models.Index(fields=['ativo']),
            models.Index(fields=['posto_grad']),
            models.Index(fields=['situacao']),
            models.Index(fields=['quadro']),
            models.Index(fields=['upm']),
            models.Index(fields=['sangue']),
            models.Index(fields=['inclusao']),
            models.Index(fields=['cnh_validade']),
        ]

# Signal para atualizar o campo de junção antes de salvar a instância
@receiver(pre_save, sender=Policial)
def atualizar_campo_juncao(sender, instance, **kwargs):
    if instance.posto_grad and instance.quadro and instance.numero_barra and instance.barra and instance.nome_guerra:
        instance.campo_juncao = f"{instance.posto_grad} {instance.quadro} {instance.numero_barra}/{instance.barra} {instance.nome_guerra}"

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    must_change_password = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Perfil de {self.user.username}"
    
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)