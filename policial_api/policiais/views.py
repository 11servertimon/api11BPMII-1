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

# policiais/views.py
def cadastrar_pm(request):
    print("Acessando a view de cadastro de PM")  # Debug
    if request.method == 'POST':
        form = PolicialForm(request.POST)
        if form.is_valid():
            policial = form.save()  # Salva e obtém a instância
            print(f"Policial salvo: {policial.nome_guerra}")  # Debug
            return redirect('dashboard')
        else:
            print("Formulário inválido:", form.errors)  # Debug de erros
    else:
        form = PolicialForm()

    return render(request, 'policiais/cadastrar_pm/cadastrar_pm.html', {'form': form})


# Adicione estas views ao seu arquivo views.py existente
from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

# Views básicas para as páginas (você pode implementar a lógica depois)
@login_required
def listar_policiais(request):
    print("Acessando a view de listagem de policiais")  # Debug
    # Obter todos os policiais
    policiais_list = Policial.objects.all().order_by('ord', 'posto_grad', 'nome_guerra')
    print(f"Número total de policiais: {policiais_list.count()}")  # Debug
    
    # Configurar paginação
    paginator = Paginator(policiais_list, 10)
    page_number = request.GET.get('page')
    policiais = paginator.get_page(page_number)
    
    context = {
        'policiais': policiais,
    }
    return render(request, 'policiais/listar_policiais/listar_policiais.html', context)

@login_required
def importar_militares(request):
    return render(request, 'militares/importar.html')

@login_required
def exportar_militares(request):
    return render(request, 'militares/exportar.html')

@login_required
def relatorio_situacao(request):
    return render(request, 'relatorios/situacao.html')

@login_required
def relatorio_posto(request):
    return render(request, 'relatorios/posto.html')

@login_required
def relatorio_quadro(request):
    return render(request, 'relatorios/quadro.html')

@login_required
def relatorio_upm(request):
    return render(request, 'relatorios/upm.html')

@login_required
def estatisticas_gerais(request):
    return render(request, 'relatorios/estatisticas.html')

@login_required
def consulta_avancada(request):
    return render(request, 'consultas/avancada.html')

@login_required
def consulta_nome(request):
    return render(request, 'consultas/nome.html')

@login_required
def consulta_matricula(request):
    return render(request, 'consultas/matricula.html')

@login_required
def consulta_cpf(request):
    return render(request, 'consultas/cpf.html')

@login_required
def gerenciar_usuarios(request):
    return render(request, 'configuracoes/usuarios.html')

@login_required
def perfis_acesso(request):
    return render(request, 'configuracoes/perfis.html')

@login_required
def opcoes_sistema(request):
    return render(request, 'configuracoes/sistema.html')

@login_required
def backup_dados(request):
    return render(request, 'utilitarios/backup.html')

@login_required
def visualizar_logs(request):
    return render(request, 'utilitarios/logs.html')

@login_required
def ajuda_documentacao(request):
    return render(request, 'utilitarios/ajuda.html')

@login_required
def perfil_usuario(request):
    return render(request, 'perfil/usuario.html')

@login_required
def alterar_senha(request):
    return render(request, 'perfil/alterar_senha.html')

@login_required
def preferencias_usuario(request):
    return render(request, 'perfil/preferencias.html')

def custom_logout(request):
    logout(request)
    return redirect('login')