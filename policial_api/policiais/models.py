from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import pre_save
from django.dispatch import receiver

class Policial(models.Model):
    ord = models.IntegerField(verbose_name="Ordem", null=True, blank=True)
    area = models.CharField(max_length=150, verbose_name="Área", null=True, blank=True)
    upm = models.CharField(max_length=150, verbose_name="UPM", null=True, blank=True)
    municipio = models.CharField(max_length=150, verbose_name="Município", null=True, blank=True)
    posto_grad = models.CharField(max_length=150, verbose_name="Posto/Graduação", null=True, blank=True)
    quadro = models.CharField(max_length=150, verbose_name="Quadro", null=True, blank=True)
    numero_barra = models.CharField(max_length=150, verbose_name="Número", null=True, blank=True)
    barra = models.CharField(max_length=150, verbose_name="Barra", null=True, blank=True)
    nome_guerra = models.CharField(max_length=150, verbose_name="Nome de Guerra", null=True, blank=True)
    nome_completo = models.CharField(max_length=150, verbose_name="Nome Completo", null=True, blank=True)
    campo_juncao = models.CharField(max_length=300, verbose_name="Campo de Junção", null=True, blank=True)
    upm_classificado = models.CharField(max_length=150, verbose_name="UPM Classificado", null=True, blank=True)
    upm_servindo = models.CharField(max_length=150, verbose_name="UPM Servindo", null=True, blank=True)
    situacao = models.CharField(max_length=150, verbose_name="Situação", null=True, blank=True)
    atividade = models.CharField(max_length=150, verbose_name="Atividade", null=True, blank=True)
    destino = models.CharField(max_length=150, verbose_name="Destino", null=True, blank=True)
    local = models.CharField(max_length=150, verbose_name="Local", null=True, blank=True)
    comportamento = models.CharField(max_length=150, verbose_name="Comportamento", null=True, blank=True)
    camiseta = models.CharField(max_length=150, verbose_name="Camisérmica", null=True, blank=True)
    gandola = models.CharField(max_length=150, verbose_name="Gandola", null=True, blank=True)
    calca = models.CharField(max_length=150, verbose_name="Calça", null=True, blank=True)
    pe = models.CharField(max_length=150, verbose_name="Pé", null=True, blank=True)
    cobertura = models.CharField(max_length=150, verbose_name="Cobertura", null=True, blank=True)
    inclusao = models.DateField(verbose_name="Data de Inclusão", null=True, blank=True)
    data_ultima_promocao = models.DateField(verbose_name="Data Última Promoção", null=True, blank=True)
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
    cutis = models.CharField(max_length=150, verbose_name="Cútis", blank=True, null=True)
    sangue = models.CharField(max_length=150, verbose_name="Tipo Sanguíneo", blank=True, null=True)
    sexo = models.CharField(max_length=1, choices=[('M', 'Masculino'), ('F', 'Feminino')], verbose_name="Sexo", null=True, blank=True)
    pai = models.CharField(max_length=150, verbose_name="Nome do Pai", blank=True, null=True)
    mae = models.CharField(max_length=150, verbose_name="Nome da Mãe", blank=True, null=True)
    naturalidade = models.CharField(max_length=150, verbose_name="Naturalidade", blank=True, null=True)
    estado_civil = models.CharField(max_length=150, verbose_name="Estado Civil", blank=True, null=True)
    grau_instrucao = models.CharField(max_length=150, verbose_name="Grau de Instrução", blank=True, null=True)
    curso = models.CharField(max_length=150, verbose_name="Curso", blank=True, null=True)
    habilidades = models.TextField(verbose_name="Habilidades", blank=True, null=True)
    idioma = models.CharField(max_length=150, verbose_name="Idioma", blank=True, null=True)
    pasep = models.CharField(max_length=150, verbose_name="PASEP", blank=True, null=True)
    ativo = models.BooleanField(default=True, verbose_name="Ativo", null=True, blank=True)

    def __str__(self):
        return self.campo_juncao

    class Meta:
        verbose_name = "Militar"
        verbose_name_plural = "Militares"

# Signal para atualizar o campo de junção antes de salvar a instância
@receiver(pre_save, sender=Policial)
def atualizar_campo_juncao(sender, instance, **kwargs):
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