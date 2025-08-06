# policiais/views.py
from rest_framework import generics
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from .models import Policial
from .serializers import PolicialSerializer
from drf_yasg.utils import swagger_auto_schema

class PolicialListCreateView(generics.ListCreateAPIView):
    queryset = Policial.objects.all()
    serializer_class = PolicialSerializer
    permission_classes = [IsAdminUser]

    @swagger_auto_schema(
        operation_description="Lista todos os policiais ou cria um novo policial",
        responses={201: PolicialSerializer, 400: "Bad Request"}
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

class PolicialDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Policial.objects.all()
    serializer_class = PolicialSerializer
    permission_classes = [IsAdminUser]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_description="Obtém, atualiza ou deleta um policial específico",
        responses={200: PolicialSerializer, 404: "Not Found", 400: "Bad Request"}
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

