from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class MilitaryPersonnel(models.Model):
    # Constants for choices
    GENDER_CHOICES = [('M', 'Masculino'), ('F', 'Feminino')]
    MARITAL_STATUS_CHOICES = [
        ('SOLTEIRO', 'Solteiro(a)'),
        ('CASADO', 'Casado(a)'),
        ('DIVORCIADO', 'Divorciado(a)'),
        ('VIUVO', 'Viúvo(a)'),
        ('SEPARADO', 'Separado(a)'),
    ]
    
    # Basic data
    registration_number = models.CharField('Nº Matrícula', max_length=20, unique=True)
    war_name = models.CharField('Nome de Guerra', max_length=100)
    full_name = models.CharField('Nome Completo', max_length=200)
    cpf = models.CharField('CPF', max_length=14, unique=True)
    birth_date = models.DateField('Data de Nascimento')
    email = models.EmailField('E-mail', blank=True, null=True)
    gender = models.CharField('Sexo', max_length=1, choices=GENDER_CHOICES)
    
    # Military data
    area = models.CharField('Área', max_length=50)
    upm = models.CharField('UPM', max_length=50)
    municipality = models.CharField('Município', max_length=100)
    post = models.CharField('Posto', max_length=50)
    rank = models.CharField('Graduação', max_length=50)
    cadre = models.CharField('Quadro', max_length=50)
    classified_upm = models.CharField('UPM Classificado', max_length=50)
    serving_upm = models.CharField('UPM Servindo', max_length=50)
    situation = models.CharField('Situação', max_length=50)
    activity = models.CharField('Atividade', max_length=100)
    destination = models.CharField('Destino', max_length=100, blank=True, null=True)
    location = models.CharField('Local', max_length=100, blank=True, null=True)
    behavior = models.CharField('Comportamento', max_length=50, blank=True, null=True)
    
    # Uniform sizes
    shirt_size = models.CharField('Camiseta', max_length=10, blank=True, null=True)
    gandola_size = models.CharField('Gandola', max_length=10, blank=True, null=True)
    pants_size = models.CharField('Calça', max_length=10, blank=True, null=True)
    foot_size = models.CharField('Pé', max_length=10, blank=True, null=True)
    headgear_size = models.CharField('Cobertura', max_length=10, blank=True, null=True)
    
    # Important dates
    inclusion_date = models.DateField('Data de Inclusão')
    last_promotion_date = models.DateField('Data da Última Promoção', blank=True, null=True)
    
    # Documents
    pmma_id = models.CharField('CI PMMA', max_length=50, blank=True, null=True)
    driver_license = models.CharField('CNH Registro', max_length=50, blank=True, null=True)
    driver_license_expiry = models.DateField('CNH Validade', blank=True, null=True)
    driver_license_category = models.CharField('Categoria CNH', max_length=5, blank=True, null=True)
    
    # Electoral data
    voter_registration = models.CharField('Título Eleitoral - Inscrição', max_length=50, blank=True, null=True)
    voter_zone = models.CharField('Título Eleitoral - Zona', max_length=10, blank=True, null=True)
    voter_section = models.CharField('Título Eleitoral - Seção', max_length=10, blank=True, null=True)
    
    # Bank data
    bank = models.CharField('Banco', max_length=50, blank=True, null=True)
    agency = models.CharField('Agência', max_length=20, blank=True, null=True)
    account = models.CharField('Conta Corrente', max_length=20, blank=True, null=True)
    
    # Contact
    mobile_phone = models.CharField('Telefone Celular', max_length=20, blank=True, null=True)
    home_phone = models.CharField('Telefone Residencial', max_length=20, blank=True, null=True)
    address = models.TextField('Endereço', blank=True, null=True)
    neighborhood = models.CharField('Bairro', max_length=100, blank=True, null=True)
    address_municipality = models.CharField('Município (Endereço)', max_length=100, blank=True, null=True)
    zip_code = models.CharField('CEP', max_length=10, blank=True, null=True)
    
    # Physical characteristics
    height = models.DecimalField(
        'Altura (m)', 
        max_digits=3, 
        decimal_places=2, 
        blank=True, 
        null=True,
        validators=[MinValueValidator(0.5), MaxValueValidator(2.5)]
    )
    weight = models.DecimalField(
        'Peso (kg)', 
        max_digits=5, 
        decimal_places=2, 
        blank=True, 
        null=True,
        validators=[MinValueValidator(30), MaxValueValidator(300)]
    )
    skin_color = models.CharField('Cútis', max_length=50, blank=True, null=True)
    blood_type = models.CharField('Tipo Sanguíneo', max_length=5, blank=True, null=True)
    
    # Family
    father_name = models.CharField('Pai', max_length=200, blank=True, null=True)
    mother_name = models.CharField('Mãe', max_length=200, blank=True, null=True)
    birth_place = models.CharField('Naturalidade', max_length=100, blank=True, null=True)
    
    # Personal data
    marital_status = models.CharField(
        'Estado Civil', 
        max_length=20, 
        choices=MARITAL_STATUS_CHOICES, 
        blank=True, 
        null=True
    )
    education_level = models.CharField('Grau de Instrução', max_length=100, blank=True, null=True)
    course = models.CharField('Curso', max_length=200, blank=True, null=True)
    skills = models.TextField('Habilidades', blank=True, null=True)
    languages = models.TextField('Idiomas', blank=True, null=True)
    pasep = models.CharField('PASEP', max_length=50, blank=True, null=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Military Personnel'
        verbose_name_plural = 'Military Personnel'
        ordering = ['war_name']
        indexes = [
            models.Index(fields=['war_name']),
            models.Index(fields=['registration_number']),
            models.Index(fields=['cpf']),
        ]
    
    def __str__(self):
        return f"{self.war_name} ({self.registration_number})"
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('military-personnel-detail', kwargs={'pk': self.pk})