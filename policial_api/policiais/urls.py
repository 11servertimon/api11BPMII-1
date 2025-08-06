# policiais/urls.py
from django.urls import path
from .views import PolicialListCreateView, PolicialDetailView

urlpatterns = [
    path('api/v1/policiais/', PolicialListCreateView.as_view(), name='policial-list-create'),
    path('api/v1/policiais/<int:pk>/', PolicialDetailView.as_view(), name='policial-detail'),
]

