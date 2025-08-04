from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MilitaryPersonnelViewSet

router = DefaultRouter()
router.register(r'military-personnel', MilitaryPersonnelViewSet, basename='military-personnel')

urlpatterns = [
    path('v1/', include(router.urls)),  # Versão 1
    path('v2/', include(router.urls)),  # Versão 2, quando necessário
    path('military-personnel/<int:pk>/activate/', 
         MilitaryPersonnelViewSet.as_view({'patch': 'activate'}), 
         name='military-personnel-activate'),
    path('military-personnel/<int:pk>/deactivate/', 
         MilitaryPersonnelViewSet.as_view({'patch': 'deactivate'}), 
         name='military-personnel-deactivate'),
]