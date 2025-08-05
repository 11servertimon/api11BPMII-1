# policiais/models.py
from django.db import models

class Policial(models.Model):
    nome = models.CharField(max_length=255)
    numero_identificacao = models.CharField(max_length=50, unique=True)
    patente = models.CharField(max_length=100)
    batalhao = models.CharField(max_length=100)
    data_ingresso = models.DateField()

    def __str__(self):
        return f"{self.nome} ({self.numero_identificacao})"

    class Meta:
        verbose_name = "Policial"
        verbose_name_plural = "Policiais"