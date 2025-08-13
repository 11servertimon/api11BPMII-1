from django.db import models
from django.db.models.signals import pre_save
from django.dispatch import receiver

class Policial(models.Model):
    ord = models.IntegerField(verbose_name="Ordem")
    area = models.CharField(max_length=150, verbose_name="Área")
    upm = models.CharField(max_length=150, verbose_name="UPM")
    municipio = models.CharField(max_length=150, verbose_name="Município")
    posto_grad = models.CharField(max_length=150, verbose_name="Posto/Graduação")
    quadro = models.CharField(max_length=150, verbose_name="Quadro")
    numero_barra = models.CharField(max_length=150, verbose_name="Número")
    barra = models.CharField(max_length=150, verbose_name="Barra")
    nome_guerra = models.CharField(max_length=150, verbose_name="Nome de Guerra")
    nome_completo = models.CharField(max_length=150, verbose_name="Nome Completo")
    campo_juncao = models.CharField(max_length=300, verbose_name="Campo de Junção")
    upm_classificado = models.CharField(max_length=150, verbose_name="UPM Classificado")
    upm_servindo = models.CharField(max_length=150, verbose_name="UPM Servindo")
    situacao = models.CharField(max_length=150, verbose_name="Situação")
    atividade = models.CharField(max_length=150, verbose_name="Atividade")
    destino = models.CharField(max_length=150, verbose_name="Destino")
    local = models.CharField(max_length=150, verbose_name="Local")
    comportamento = models.CharField(max_length=150, verbose_name="Comportamento")
    camiseta = models.CharField(max_length=150, verbose_name="Camisérmica")
    gandola = models.CharField(max_length=150, verbose_name="Gandola")
    calca = models.CharField(max_length=150, verbose_name="Calça")
    pe = models.CharField(max_length=150, verbose_name="Pé")
    cobertura = models.CharField(max_length=150, verbose_name="Cobertura")
    inclusao = models.DateField(verbose_name="Data de Inclusão")
    data_ultima_promocao = models.DateField(verbose_name="Data Última Promoção", null=True, blank=True)
    matricula = models.CharField(max_length=150, verbose_name="Matrícula")
    id_ci_pmma = models.CharField(max_length=150, verbose_name="ID CI PMMA")
    cpf = models.CharField(max_length=150, verbose_name="CPF")
    nascimento = models.DateField(verbose_name="Data de Nascimento")
    email = models.EmailField(verbose_name="E-mail", blank=True)
    cnh_registro = models.CharField(max_length=150, verbose_name="CNH Registro", blank=True)
    cnh_validade = models.DateField(verbose_name="CNH Validade", null=True, blank=True)
    categoria = models.CharField(max_length=150, verbose_name="Categoria", blank=True)
    te_insc = models.CharField(max_length=150, verbose_name="Título Eleitor Inscrição", blank=True)
    te_zona = models.CharField(max_length=150, verbose_name="Título Eleitor Zona", blank=True)
    te_secao = models.CharField(max_length=150, verbose_name="Título Eleitor Seção", blank=True)
    banco = models.CharField(max_length=150, verbose_name="Banco", blank=True)
    agencia = models.CharField(max_length=150, verbose_name="Agência", blank=True)
    conta_corrente = models.CharField(max_length=150, verbose_name="Conta Corrente", blank=True)
    tel_celular = models.CharField(max_length=150, verbose_name="Telefone Celular", blank=True)
    tel_residencia = models.CharField(max_length=150, verbose_name="Telefone Residência", blank=True)
    endereco = models.CharField(max_length=150, verbose_name="Endereço", blank=True)
    bairro = models.CharField(max_length=150, verbose_name="Bairro", blank=True)
    municipio_end = models.CharField(max_length=150, verbose_name="Município Endereço", blank=True)
    cep = models.CharField(max_length=150, verbose_name="CEP", blank=True)
    altura = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Altura", null=True, blank=True)
    peso = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Peso", null=True, blank=True)
    cutis = models.CharField(max_length=150, verbose_name="Cútis", blank=True)
    sangue = models.CharField(max_length=150, verbose_name="Tipo Sanguíneo", blank=True)
    sexo = models.CharField(max_length=1, choices=[('M', 'Masculino'), ('F', 'Feminino')], verbose_name="Sexo")
    pai = models.CharField(max_length=150, verbose_name="Nome do Pai", blank=True)
    mae = models.CharField(max_length=150, verbose_name="Nome da Mãe", blank=True)
    naturalidade = models.CharField(max_length=150, verbose_name="Naturalidade", blank=True)
    estado_civil = models.CharField(max_length=150, verbose_name="Estado Civil", blank=True)
    grau_instrucao = models.CharField(max_length=150, verbose_name="Grau de Instrução", blank=True)
    curso = models.CharField(max_length=150, verbose_name="Curso", blank=True)
    habilidades = models.TextField(verbose_name="Habilidades", blank=True)
    idioma = models.CharField(max_length=150, verbose_name="Idioma", blank=True)
    pasep = models.CharField(max_length=150, verbose_name="PASEP", blank=True)
    ativo = models.BooleanField(default=True, verbose_name="Ativo")

    def __str__(self):
        return self.campo_juncao

    class Meta:
        verbose_name = "Militar"
        verbose_name_plural = "Militares"

# Signal para atualizar o campo de junção antes de salvar a instância
@receiver(pre_save, sender=Policial)
def atualizar_campo_juncao(sender, instance, **kwargs):
    instance.campo_juncao = f"{instance.posto_grad} {instance.quadro} {instance.numero_barra}/{instance.barra} {instance.nome_guerra}"
