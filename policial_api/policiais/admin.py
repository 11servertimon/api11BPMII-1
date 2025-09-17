from django.contrib import admin

from .models import Policial


class PolicialAdmin(admin.ModelAdmin):
    # Definindo os campos a serem exibidos na listagem do painel
    list_display = (
        "posto_grad",
        "quadro",
        "numero_barra",
        "barra",
        "nome_guerra",
        "campo_juncao",
        "situacao",
        "atividade",
    )

    # Permitindo a busca por alguns campos
    search_fields = (
        "posto_grad",
        "quadro",
        "nome_guerra",
        "campo_juncao",
        "matricula",
        "cpf",
    )

    # Filtros para facilitar a busca por algumas colunas
    list_filter = ("situacao", "atividade", "sexo", "estado_civil")

    # Campos que podem ser editados diretamente na lista de objetos
    list_editable = ("situacao", "atividade")

    # Exibição dos campos no formulário de criação/edição
    fieldsets = (
        (
            None,
            {
                "fields": (
                    "area",
                    "upm",
                    "municipio",
                    "posto_grad",
                    "quadro",
                    "numero_barra",
                    "barra",
                    "nome_guerra",
                    "nome_completo",
                    "campo_juncao",
                )
            },
        ),
        (
            "Dados Pessoais",
            {
                "fields": (
                    "cpf",
                    "nascimento",
                    "sexo",
                    "naturalidade",
                    "estado_civil",
                    "pai",
                    "mae",
                    "grau_instrucao",
                    "curso",
                    "habilidades",
                    "idioma",
                )
            },
        ),
        (
            "Endereço e Contato",
            {
                "fields": (
                    "endereco",
                    "bairro",
                    "municipio_end",
                    "cep",
                    "tel_celular",
                    "tel_residencia",
                    "email",
                )
            },
        ),
        (
            "Informações Adicionais",
            {
                "fields": (
                    "matricula",
                    "id_ci_pmma",
                    "pasep",
                    "banco",
                    "agencia",
                    "conta_corrente",
                    "te_insc",
                    "te_zona",
                    "te_secao",
                )
            },
        ),
        (
            "Situação e Atividade",
            {"fields": ("situacao", "atividade", "destino", "comportamento", "local")},
        ),
        ("Uniforme", {"fields": ("camiseta", "gandola", "calca", "pe", "cobertura")}),
        (
            "Dados de Inclusão e Promoção",
            {"fields": ("inclusao",)},  # ✅ CORRETO - com vírgula para criar tupla
        ),
    )

    # Exibir filtros de data de inclusão e última promoção no painel de administração
    date_hierarchy = "inclusao"

    # Definindo a ordem de exibição dos objetos
    ordering = ("-inclusao",)

    # Configurações de lista paginada
    list_per_page = 25


# Registrando o modelo e a classe de administração
admin.site.register(Policial, PolicialAdmin)
