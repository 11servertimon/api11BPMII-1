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
from rest_framework.authentication import TokenAuthentication
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
# Adicione estas views ao seu arquivo views.py existente
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
import csv
import pandas as pd
import json
from openpyxl import Workbook
from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
import tempfile
import os
from django.shortcuts import render
from django.db.models import Count, Q
from django.contrib.auth.decorators import login_required
from .models import Policial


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
    authentication_classes = [TokenAuthentication]  # Confirma que o token é utilizado
    permission_classes = [IsAuthenticated]  # Pode ser alterado para permitir qualquer usuário autenticado

    def delete(self, request, *args, **kwargs):
        user = request.user
        print(f"Usuário autenticado: {user.username}, Admin: {user.is_staff}")  # Verifica se é admin
        return super().delete(request, *args, **kwargs)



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
        


@login_required
def dashboard(request):
    print("Acessando a dashboard")  # Debug
    # Dados gerais
    total_militares = Policial.objects.count()
    militares_ativos = Policial.objects.filter(ativo=True).count()
    militares_inativos = total_militares - militares_ativos
    
    # Distribuição por posto/graduação - tratamento para valores nulos
    distribuicao_posto = Policial.objects.values('posto_grad').annotate(
        total=Count('id')
    ).order_by('posto_grad')
    
    # Converter para lista e tratar valores None
    distribuicao_posto_list = []
    for item in distribuicao_posto:
        item['posto_grad'] = item['posto_grad'] or 'Não informado'
        distribuicao_posto_list.append(item)
    
    # Distribuição por situação - tratamento similar
    distribuicao_situacao = Policial.objects.values('situacao').annotate(
        total=Count('id')
    ).order_by('situacao')
    
    distribuicao_situacao_list = []
    for item in distribuicao_situacao:
        item['situacao'] = item['situacao'] or 'Não informado'
        distribuicao_situacao_list.append(item)
    
    # Distribuição por quadro
    distribuicao_quadro = Policial.objects.values('quadro').annotate(
        total=Count('id')
    ).order_by('quadro')
    
    distribuicao_quadro_list = []
    for item in distribuicao_quadro:
        item['quadro'] = item['quadro'] or 'Não informado'
        distribuicao_quadro_list.append(item)
    
    # Distribuição por UPM
    distribuicao_upm = Policial.objects.values('upm').annotate(
        total=Count('id')
    ).exclude(upm__isnull=True).exclude(upm='').order_by('-total')[:10]
    
    # Militares que precisam atualizar documentação
    from datetime import date
    hoje = date.today()
    documentos_vencidos = Policial.objects.filter(
        Q(cnh_validade__lt=hoje) | Q(cnh_validade__isnull=True)
    ).count()
    
    # Últimos militares cadastrados
    ultimos_cadastrados = Policial.objects.all().order_by('-inclusao')[:5]
    
    # Contagem por tipo sanguíneo
    distribuicao_sangue = Policial.objects.values('sangue').annotate(
        total=Count('id')
    ).order_by('sangue')
    
    distribuicao_sangue_list = []
    for item in distribuicao_sangue:
        item['sangue'] = item['sangue'] or 'Não informado'
        distribuicao_sangue_list.append(item)
    
    context = {
        'total_militares': total_militares,
        'militares_ativos': militares_ativos,
        'militares_inativos': militares_inativos,
        'distribuicao_posto': distribuicao_posto_list,
        'distribuicao_situacao': distribuicao_situacao_list,
        'distribuicao_quadro': distribuicao_quadro_list,
        'distribuicao_upm': list(distribuicao_upm),
        'documentos_vencidos': documentos_vencidos,
        'ultimos_cadastrados': ultimos_cadastrados,
        'distribuicao_sangue': distribuicao_sangue_list,
    }
    
    # DEBUG: Verifique os dados no console
    print("DEBUG - Dados da dashboard:")
    print(f"Total militares: {total_militares}")
    print(f"Distribuição posto: {distribuicao_posto_list}")
    print(f"Distribuição situação: {distribuicao_situacao_list}")
    
    return render(request, 'policiais/dashboard.html', context)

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
                    return redirect('/dashboard')  # Redireciona para a página de troca de senha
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

@login_required
def cadastrar_ou_editar_pm(request, id=None):
    if id:
        # Editar um policial existente
        policial = get_object_or_404(Policial, id=id)
    else:
        # Criar um novo policial
        policial = None

    if request.method == 'POST':
        form = PolicialForm(request.POST, instance=policial)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('listar_policiais'))  # Redireciona para a lista de policiais
    else:
        form = PolicialForm(instance=policial)

    return render(request, 'policiais/cadastrar_pm/cadastrar_pm.html', {'form': form})





# Views básicas para as páginas (você pode implementar a lógica depois)
from django.db.models import Case, When, Value, IntegerField
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Policial

@login_required
def listar_policiais(request):
    print("Acessando a view de listagem de policiais")  # Debug
    
    # Definir a ordem hierárquica dos postos/graduações
    hierarquia = {
        'CEL': 1,      # Coronel (maior posto)
        'TC': 2,       # Tenente Coronel
        'MAJ': 3,      # Major
        'CAP': 4,      # Capitão
        '2º TEN': 5,   # 2º Tenente
        '1º TEN': 6,   # 1º Tenente
        '1º SGT': 7,   # 1º Sargento
        '2º SGT': 8,   # 2º Sargento
        '3º SGT': 9,   # 3º Sargento
        'CB': 10,      # Cabo
        'SD': 11,      # Soldado (menor posto)
    }
    
    # Criar as condições para ordenação hierárquica
    when_conditions = [
        When(posto_grad=posto, then=Value(prioridade))
        for posto, prioridade in hierarquia.items()
    ]
    
    # Obter todos os policiais ordenados por hierarquia e depois por nome_guerra
    policiais_list = Policial.objects.annotate(
        hierarquia_ordem=Case(
            *when_conditions,
            default=Value(99),  # Valor alto para postos não listados (ficam no final)
            output_field=IntegerField()
        )
    ).order_by('hierarquia_ordem', 'nome_guerra')
    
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
def importar_dados(request):
    if request.method == 'POST' and request.FILES['file']:
        file = request.FILES['file']
        file_type = request.POST.get('file_type')
        message = None
        
        # Processamento de arquivos CSV
        if file_type == 'csv':
            try:
                # Usando o módulo csv para ler o arquivo CSV
                decoded_file = file.read().decode('utf-8')
                csv_reader = csv.DictReader(decoded_file.splitlines())
                
                for row in csv_reader:
                    # Supondo que os dados do CSV são compatíveis com o modelo
                    Policial.objects.create(
                        nome_guerra=row['Nome de Guerra'],
                        posto_grad=row['Posto/Graduação'],
                        quadro=row['Quadro'],
                        numero_barra=row['Número/Barra'],
                        ativo=row['Status'] == 'Ativo',  # Ajuste conforme o formato do CSV
                    )
                message = "Dados importados com sucesso!"
            except Exception as e:
                message = f"Erro ao importar o arquivo CSV: {e}"
        
        # Processamento de arquivos Excel (XLSX)
        elif file_type == 'excel':
            try:
                # Usando pandas para ler o arquivo Excel
                df = pd.read_excel(file)
                
                for _, row in df.iterrows():
                    Policial.objects.create(
                        nome_guerra=row['Nome de Guerra'],
                        posto_grad=row['Posto/Graduação'],
                        quadro=row['Quadro'],
                        numero_barra=row['Número/Barra'],
                        ativo=row['Status'] == 'Ativo',
                    )
                message = "Dados importados com sucesso!"
            except Exception as e:
                message = f"Erro ao importar o arquivo Excel: {e}"

        # Processamento de arquivos JSON
        elif file_type == 'json':
            try:
                # Usando o método json para carregar o arquivo JSON
                data = json.load(file)
                
                for item in data:
                    Policial.objects.create(
                        nome_guerra=item['Nome de Guerra'],
                        posto_grad=item['Posto/Graduação'],
                        quadro=item['Quadro'],
                        numero_barra=item['Número/Barra'],
                        ativo=item['Status'] == 'Ativo',
                    )
                message = "Dados importados com sucesso!"
            except Exception as e:
                message = f"Erro ao importar o arquivo JSON: {e}"

        else:
            message = "Formato de arquivo inválido."

        return render(request, 'policial/importar_dados', {'message': message})

    return render(request, 'policiais/importar_dados/importar_dados.html')




def exportar_dados(request):
    try:
        # 1. Buscar os dados do banco
        policiais = Policial.objects.all()
        
        # 2. Criar o workbook do Excel
        wb = Workbook()
        ws = wb.active
        ws.title = "Policiais Militares"
        
        # 3. Adicionar cabeçalhos
        headers = ['Posto/Graduação', 'Quadro', 'Número/Barra', 'Nome de Guerra', 'Status']
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal='center')
        
        # 4. Adicionar dados
        for row_num, policial in enumerate(policiais, 2):
            ws.cell(row=row_num, column=1, value=policial.posto_grad or '')
            ws.cell(row=row_num, column=2, value=policial.quadro or '')
            ws.cell(row=row_num, column=3, value=f"{policial.numero_barra or ''}/{policial.barra or ''}")
            ws.cell(row=row_num, column=4, value=policial.nome_guerra or '')
            ws.cell(row=row_num, column=5, value='Ativo' if policial.ativo else 'Inativo')
        
        # 5. Ajustar largura das colunas
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = (max_length + 2)
            ws.column_dimensions[column_letter].width = adjusted_width
        
        # 6. Criar resposta HTTP
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename="policiais_militares.xlsx"'
        
        # 7. Salvar workbook na resposta
        wb.save(response)
        
        return response
        
    except Exception as e:
        # Em caso de erro, retornar uma resposta de erro
        return HttpResponse(f"Erro ao exportar dados: {str(e)}", status=500)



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