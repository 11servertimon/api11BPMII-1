from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
import json
from .models import Policial, LogEntry, AuditLog


class PolicialAdmin(admin.ModelAdmin):
    # Definindo os campos a serem exibidos na listagem do painel
    list_display = ('posto_grad', 'quadro', 'numero_barra', 'barra', 'nome_guerra', 'campo_juncao', 'situacao', 'atividade', 'view_audit_log')
    
    # Permitindo a busca por alguns campos
    search_fields = ('posto_grad', 'quadro', 'nome_guerra', 'campo_juncao', 'matricula', 'cpf')

    # Filtros para facilitar a busca por algumas colunas
    list_filter = ('situacao', 'atividade', 'sexo', 'estado_civil')

    # Campos que podem ser editados diretamente na lista de objetos
    list_editable = ('situacao', 'atividade')

    # Exibição dos campos no formulário de criação/edição
    fieldsets = (
        (None, {
            'fields': ('area', 'upm', 'municipio', 'posto_grad', 'quadro', 'numero_barra', 'barra', 'nome_guerra', 'nome_completo', 'campo_juncao')
        }),
        ('Dados Pessoais', {
            'fields': ('cpf', 'nascimento', 'sexo', 'naturalidade', 'estado_civil', 'pai', 'mae', 'grau_instrucao', 'curso', 'habilidades', 'idioma')
        }),
        ('Endereço e Contato', {
            'fields': ('endereco', 'bairro', 'municipio_end', 'cep', 'tel_celular', 'tel_residencia', 'email')
        }),
        ('Informações Adicionais', {
            'fields': ('matricula', 'id_ci_pmma', 'pasep', 'banco', 'agencia', 'conta_corrente', 'te_insc', 'te_zona', 'te_secao')
        }),
        ('Situação e Atividade', {
            'fields': ('situacao', 'atividade', 'destino', 'comportamento', 'local')
        }),
        ('Uniforme', {
            'fields': ('camiseta', 'gandola', 'calca', 'pe', 'cobertura')
        }),
        ('Dados de Inclusão e Promoção', {
            'fields': ('inclusao',)  # ✅ CORRETO - com vírgula para criar tupla
        }),
        ('Auditoria', {
            'fields': ('view_audit_log',),
            'classes': ('collapse',)
        }),
    )

    # Exibir filtros de data de inclusão e última promoção no painel de administração
    date_hierarchy = 'inclusao'

    # Definindo a ordem de exibição dos objetos
    ordering = ('-inclusao',)

    # Configurações de lista paginada
    list_per_page = 25

    # Campos somente leitura
    readonly_fields = ('view_audit_log',)

    def view_audit_log(self, obj):
        if obj.id:
            return format_html(
                '<a class="button" href="{}">Ver Logs de Auditoria</a>',
                reverse('policial_audit_log', args=[obj.id])
            )
        return "-"
    view_audit_log.short_description = 'Logs de Auditoria'


# Registrando o modelo e a classe de administração
admin.site.register(Policial, PolicialAdmin)
admin.site.register(LogEntry)


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'modelo', 'objeto_id', 'acao', 'usuario', 'endereco_ip')
    list_filter = ('modelo', 'acao', 'timestamp', 'usuario')
    search_fields = ('modelo', 'objeto_id', 'usuario__username', 'endereco_ip')
    readonly_fields = ('timestamp', 'modelo', 'objeto_id', 'acao', 'alteracoes', 'usuario', 'endereco_ip', 'alteracoes_formatadas')
    date_hierarchy = 'timestamp'
    
    def has_add_permission(self, request):
        return False
        
    def has_change_permission(self, request, obj=None):
        return False
        
    def has_delete_permission(self, request, obj=None):
        return False
        
    def alteracoes_formatadas(self, obj):
        if obj.alteracoes:
            try:
                data = json.loads(obj.alteracoes)
                return format_html('<pre>{}</pre>', json.dumps(data, indent=2, ensure_ascii=False))
            except:
                return obj.alteracoes
        return "-"
    alteracoes_formatadas.short_description = 'Alterações (Formatadas)'
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('timestamp', 'modelo', 'objeto_id', 'acao', 'usuario', 'endereco_ip')
        }),
        ('Alterações', {
            'fields': ('alteracoes_formatadas',),
            'classes': ('collapse',)
        }),
    )