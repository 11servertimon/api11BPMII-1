from django.urls import path

from . import views
from .views import (ChangePasswordView, CheckPasswordChangeView,
                    PolicialDetailView, PolicialListCreateView,
                    ajuda_documentacao, alterar_senha, backup_dados,
                    cadastrar_ou_editar_pm, cadastrar_pm, consulta_avancada,
                    consulta_cpf, consulta_matricula, consulta_nome,
                    custom_logout, dashboard_view, estatisticas_gerais,
                    exportar_militares, gerenciar_usuarios, importar_militares,
                    listar_policiais, opcoes_sistema, perfil_usuario,
                    perfis_acesso, preferencias_usuario, relatorio_posto,
                    relatorio_quadro, relatorio_situacao, relatorio_upm,
                    visualizar_logs)

urlpatterns = [
    # Redirecionamento para a página de login
    path("", views.login_view, name="login"),  # Página de Login ao acessar a raiz
    path("dashboard/", views.dashboard, name="dashboard"),
    # Alteração de path para editar um policial
    path(
        "cadastrar_ou_editar_pm/", views.cadastrar_ou_editar_pm, name="cadastrar_pm"
    ),  # Para criar um policial
    path(
        "cadastrar_ou_editar_pm/<int:id>/",
        views.cadastrar_ou_editar_pm,
        name="editar_pm",
    ),  # Para editar um policial
    # API endpoints
    path(
        "api/v1/policiais/",
        PolicialListCreateView.as_view(),
        name="policial-list-create",
    ),
    path(
        "api/v1/policiais/<int:pk>/",
        PolicialDetailView.as_view(),
        name="policial-detail",
    ),
    path(
        "api/v1/change-password/", ChangePasswordView.as_view(), name="change-password"
    ),
    path(
        "api/v1/check-password-change/",
        CheckPasswordChangeView.as_view(),
        name="check-password-change",
    ),
    # Gestão de Militares
    path("cadastrar_pm/", views.cadastrar_pm, name="cadastrar_pm"),
    path(
        "militares/listar_policiais/", views.listar_policiais, name="listar_policiais"
    ),
    path("militares/importar/", views.importar_militares, name="importar_militares"),
    path("militares/exportar/", views.exportar_militares, name="exportar_militares"),
    # Relatórios
    path("relatorios/situacao/", views.relatorio_situacao, name="relatorio_situacao"),
    path("relatorios/posto/", views.relatorio_posto, name="relatorio_posto"),
    path("relatorios/quadro/", views.relatorio_quadro, name="relatorio_quadro"),
    path("relatorios/upm/", views.relatorio_upm, name="relatorio_upm"),
    path(
        "relatorios/estatisticas/",
        views.estatisticas_gerais,
        name="estatisticas_gerais",
    ),
    path(
        "relatorios/situacao/exportar/csv/",
        views.exportar_relatorio_situacao_csv,
        name="exportar_relatorio_situacao",
    ),
    path(
        "relatorios/situacao/exportar/pdf/",
        views.exportar_relatorio_situacao_pdf,
        name="exportar_pdf_relatorio_situacao",
    ),
    path(
        "relatorios/posto/exportar/csv/",
        views.exportar_relatorio_posto_csv,
        name="exportar_relatorio_posto_csv",
    ),
    path(
        "relatorios/posto/exportar/pdf/",
        views.exportar_relatorio_posto_pdf,
        name="exportar_relatorio_posto_pdf",
    ),
    path(
        "relatorios/quadro/exportar/csv/",
        views.exportar_relatorio_quadro_csv,
        name="exportar_relatorio_quadro",
    ),
    path(
        "relatorios/quadro/exportar/pdf/",
        views.exportar_relatorio_quadro_pdf,
        name="exportar_relatorio_quadro_pdf",
    ),
    path(
        "relatorios/upm/exportar/csv/",
        views.exportar_relatorio_upm_csv,
        name="exportar_relatorio_upm",
    ),
    path(
        "relatorios/upm/exportar/pdf/",
        views.exportar_relatorio_upm_pdf,
        name="exportar_relatorio_upm_pdf",
    ),
    path(
        "relatorios/estatisticas/exportar/csv/",
        views.exportar_estatisticas_gerais_csv,
        name="exportar_estatisticas_gerais",
    ),
    path(
        "relatorios/estatisticas/exportar/pdf/",
        views.exportar_estatisticas_gerais_pdf,
        name="exportar_estatisticas_gerais_pdf",
    ),
    # Consultas
    path("consultas/avancada/", views.consulta_avancada, name="consulta_avancada"),
    path("consultas/nome/", views.consulta_nome, name="consulta_nome"),
    path("consultas/matricula/", views.consulta_matricula, name="consulta_matricula"),
    path("consultas/cpf/", views.consulta_cpf, name="consulta_cpf"),
    # Configurações
    path(
        "configuracoes/usuarios/", views.gerenciar_usuarios, name="gerenciar_usuarios"
    ),
    path("configuracoes/perfis/", views.perfis_acesso, name="perfis_acesso"),
    path("configuracoes/sistema/", views.opcoes_sistema, name="opcoes_sistema"),
    # Utilitários
    path("utilitarios/backup/", views.backup_dados, name="backup_dados"),
    path("utilitarios/logs/", views.visualizar_logs, name="visualizar_logs"),
    path("utilitarios/ajuda/", views.ajuda_documentacao, name="ajuda_documentacao"),
    # Perfil do usuário
    path("perfil/", views.perfil_usuario, name="perfil_usuario"),
    path("perfil/alterar-senha/", views.alterar_senha, name="alterar_senha"),
    path(
        "perfil/preferencias/", views.preferencias_usuario, name="preferencias_usuario"
    ),
    # Logout
    path("logout/", views.custom_logout, name="logout"),
]
