# from django.urls import path
# from . import views
# from .views import (
#     PolicialListCreateView, 
#     PolicialDetailView,
#     ChangePasswordView,
#     CheckPasswordChangeView, dashboard_view
# )

# urlpatterns = [
#     path('api/v1/policiais/', PolicialListCreateView.as_view(), name='policial-list-create'),
#     path('api/v1/policiais/<int:pk>/', PolicialDetailView.as_view(), name='policial-detail'),
#     path('api/v1/change-password/', ChangePasswordView.as_view(), name='change-password'),
#     path('api/v1/check-password-change/', CheckPasswordChangeView.as_view(), name='check-password-change'),
#     path('dashboard/', views.dashboard_view, name='dashboard'),
# ]

from django.urls import path
from . import views
from .views import (
    PolicialListCreateView, 
    PolicialDetailView,
    ChangePasswordView,
    CheckPasswordChangeView, dashboard_view, cadastrar_pm
)

urlpatterns = [
    # Redirecionamento para a página de login
    path('', views.login_view, name='login'),  # Página de Login ao acessar a raiz
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('api/v1/policiais/', PolicialListCreateView.as_view(), name='policial-list-create'),
    path('api/v1/policiais/<int:pk>/', PolicialDetailView.as_view(), name='policial-detail'),
    path('api/v1/change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('api/v1/check-password-change/', CheckPasswordChangeView.as_view(), name='check-password-change'),
    path('cadastrar_pm/', views.cadastrar_pm, name='cadastrar_pm'),  # Nova URL para cadastro de PM
]
