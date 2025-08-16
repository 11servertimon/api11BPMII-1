# policiais/views.py
from rest_framework import generics
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from .models import Policial
from .serializers import PolicialSerializer
from drf_yasg.utils import swagger_auto_schema
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .serializers import ChangePasswordSerializer
from django.contrib.auth import update_session_auth_hash
from .models import UserProfile
from django.shortcuts import render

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

class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        if serializer.is_valid():
            user = request.user
            if not user.check_password(serializer.data['old_password']):
                return Response({"old_password": ["Senha atual incorreta."]}, 
                              status=status.HTTP_400_BAD_REQUEST)
            
            user.set_password(serializer.data['new_password'])
            user.save()
            
            # Atualiza o perfil para indicar que a senha foi alterada
            profile = UserProfile.objects.get(user=user)
            profile.must_change_password = False
            profile.save()
            
            # Mantém o usuário logado após a troca de senha
            update_session_auth_hash(request, user)
            
            return Response({"message": "Senha alterada com sucesso."}, 
                          status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CheckPasswordChangeView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        try:
            profile = UserProfile.objects.get(user=request.user)
            return Response({"must_change_password": profile.must_change_password})
        except UserProfile.DoesNotExist:
            return Response({"must_change_password": False})
        
def dashboard_view(request):
    return render(request, 'frontend/pages/dashboard.html')

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)  # Faz o login do usuário
            try:
                profile = UserProfile.objects.get(user=user)
                if profile.must_change_password:
                    return redirect('login/change-password.html')  # Redireciona para a página de troca de senha
                else:
                    return redirect('dashboard')  # Redireciona para o dashboard
            except UserProfile.DoesNotExist:
                return redirect('dashboard')  # Caso não exista o perfil, vai para o dashboard
        else:
            return render(request, 'login/index.html', {'error_message': 'Usuário ou senha inválidos'})
    else:
        return render(request, 'login/index.html')
    
def dashboard_view(request):
    return render(request, 'policiais/dashboard.html')  # Atualizado para o caminho correto

from django.shortcuts import render, redirect
from .forms import PolicialForm

def cadastrar_pm(request):
    if request.method == 'POST':
        form = PolicialForm(request.POST)
        if form.is_valid():
            form.save()  # Salva os dados do policial no banco
            return redirect('dashboard')  # Redireciona após salvar
    else:
        form = PolicialForm()

    return render(request, 'policiais/cadastrar_pm/cadastrar_pm.html', {'form': form})  # Corrigir o caminho do template



