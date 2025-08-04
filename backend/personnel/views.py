from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import MilitaryPersonnel
from .serializers import (
    MilitaryPersonnelSerializer,
    MilitaryPersonnelListSerializer,
    MilitaryPersonnelCreateSerializer
)

class MilitaryPersonnelViewSet(viewsets.ModelViewSet):
    queryset = MilitaryPersonnel.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    
    filterset_fields = {
        'area': ['exact'],
        'upm': ['exact'],
        'municipality': ['exact'],
        'post': ['exact'],
        'rank': ['exact'],
        'situation': ['exact'],
        'gender': ['exact'],
        'blood_type': ['exact'],
        'marital_status': ['exact'],
        'inclusion_date': ['gte', 'lte', 'exact'],
    }
    
    search_fields = [
        'war_name', 'full_name', 'registration_number', 
        'cpf', 'pmma_id', 'email'
    ]
    
    ordering_fields = [
        'war_name', 'rank', 'upm', 'last_promotion_date',
        'inclusion_date', 'created_at'
    ]
    
    ordering = ['war_name']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return MilitaryPersonnelListSerializer
        if self.action == 'create':
            return MilitaryPersonnelCreateSerializer
        return MilitaryPersonnelSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            serializer.data, 
            status=status.HTTP_201_CREATED, 
            headers=headers
        )
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(
            instance, 
            data=request.data, 
            partial=partial
        )
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"detail": "Registro removido com sucesso."},
            status=status.HTTP_204_NO_CONTENT
        )
    
    @action(detail=False, methods=['get'])
    def count(self, request):
        count = self.get_queryset().count()
        return Response({'count': count})
    
    @action(detail=True, methods=['patch'])
    def activate(self, request, pk=None):
        personnel = self.get_object()
        personnel.situation = 'ATIVO'
        personnel.save()
        return Response({'status': 'activated'})
    
    @action(detail=True, methods=['patch'])
    def deactivate(self, request, pk=None):
        personnel = self.get_object()
        personnel.situation = 'INATIVO'
        personnel.save()
        return Response({'status': 'deactivated'})