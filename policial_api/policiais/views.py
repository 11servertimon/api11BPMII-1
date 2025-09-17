###################################
############# IMPORTS #############
###################################

from django.http import HttpResponse
from django.db.models import Avg, Count, Min, Q
import csv
import json
from datetime import date
from io import TextIOWrapper
from docxtpl import DocxTemplate
from django.utils.timezone import localtime
import datetime
from django.utils import timezone
from .models import Policial
import logging





import pandas as pd
from django.contrib.auth import (authenticate, login, logout,
                                 update_session_auth_hash)
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Case, Count, IntegerField, Q, Value, When
# importe o openpyxl se necessário com from openpyxl import load_workbook
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
# Adicione estas importações no início do arquivo
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from policiais.models import Policial  # Ajuste conforme seu modelo
from reportlab.lib.pagesizes import letter  # Adicione esta importação
from reportlab.pdfgen import canvas
from rest_framework import generics, status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .forms import PolicialForm
from .models import Policial, UserProfile
from .serializers import ChangePasswordSerializer, PolicialSerializer

########################################
############# VIEWS DE API #############
########################################


class PolicialListCreateView(generics.ListCreateAPIView):
    queryset = Policial.objects.all()
    serializer_class = PolicialSerializer
    permission_classes = [IsAdminUser]

    @swagger_auto_schema(
        operation_description="Lista todos os policiais ou cria um novo policial",
        responses={
            201: PolicialSerializer,
            400: "Bad Request"})
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class PolicialDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Policial.objects.all()
    serializer_class = PolicialSerializer
    # Confirma que o token é utilizado
    authentication_classes = [TokenAuthentication]
    # Pode ser alterado para permitir qualquer usuário autenticado
    permission_classes = [IsAuthenticated]

    def delete(self, request, *args, **kwargs):
        user = request.user
        print(
            f"Usuário autenticado: {
                user.username}, Admin: {
                user.is_staff}")  # Verifica se é admin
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
            return Response(
                {"must_change_password": profile.must_change_password})
        except UserProfile.DoesNotExist:
            return Response({"must_change_password": False})


#################################################
############# VIEWS DE AUTENTICAÇÃO #############
#################################################

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .models import UserProfile

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .models import UserProfile
from datetime import datetime
from django.core.serializers.json import DjangoJSONEncoder


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Tente fazer login sem modificar nenhum objeto
            try:
                login(request, user)
                
                # Verifique se precisa redirecionar para mudança de senha
                try:
                    profile = UserProfile.objects.get(user=user)
                    if profile.must_change_password:
                        return redirect('/dashboard')
                    else:
                        return redirect('dashboard')
                except UserProfile.DoesNotExist:
                    return redirect('dashboard')
                    
            except Exception as e:
                # Log do erro para debug
                print(f"Erro durante login: {e}")
                return render(request, 'login/index.html', {
                    'error_message': 'Erro interno durante o login. Contate o administrador.'
                })
        else:
            return render(request, 'login/index.html', {
                'error_message': 'Usuário ou senha inválidos'
            })
    else:
        return render(request, 'login/index.html')
    
def dashboard_view(request):
    # Atualizado para o caminho correto
    return render(request, 'policiais/dashboard.html')


def custom_logout(request):
    logout(request)
    return redirect('login')






##############################################
################## BACKUP ####################
##############################################

import json
from django.http import JsonResponse
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from .models import Policial




##############################################
############# VIEWS DE DASHBOARD #############
##############################################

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


######################################################
############# VIEWS DE CADASTRO E EDIÇÃO #############
######################################################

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

    return render(request,
                  'policiais/cadastrar_pm/cadastrar_pm.html',
                  {'form': form})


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
            # Redireciona para a lista de policiais
            return HttpResponseRedirect(reverse('listar_policiais'))
    else:
        form = PolicialForm(instance=policial)

    return render(request,
                  'policiais/cadastrar_pm/cadastrar_pm.html',
                  {'form': form})


#############################################
############# VIEWS DE LISTAGEM #############
#############################################

@login_required
def listar_policiais(request):
    print("Acessando a view de listagem de policiais")  # Debug

    # Definir a ordem hierárquica dos postos/graduações
    hierarquia = {
        'CEL': 1,
        'TC': 2,
        'MAJ': 3,
        'CAP': 4,
        '2º TEN': 5,
        '1º TEN': 6,
        'SUB TEN': 7,
        '1º SGT': 8,
        '2º SGT': 9,
        '3º SGT': 10,
        'CB': 11,
        'SD': 12,
    }

    # Criar as condições para ordenação hierárquica
    when_conditions = [
        When(posto_grad=posto, then=Value(prioridade))
        for posto, prioridade in hierarquia.items()
    ]

    # Obter todos os policiais ordenados por hierarquia e depois por
    # nome_guerra
    policiais_list = Policial.objects.annotate(
        hierarquia_ordem=Case(
            *when_conditions,
            default=Value(99),
            # Valor alto para postos não listados (ficam no final)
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
    return render(
        request,
        'policiais/listar_policiais/listar_policiais.html',
        context)

############################################################
############# VIEWS DE IMPORTAÇÃO E EXPORTAÇÃO #############
############################################################


@login_required
def importar_militares(request):
    print("Acessando a view de importação de dados")  # Debug
    if request.method == 'POST' and request.FILES['file']:
        file = request.FILES['file']
        file_type = request.POST.get('file_type')
        message = None

        # Processamento de arquivos CSV 1
        if file_type == 'csv':
            print("Processando arquivo CSV")  # Debug
            try:
                # Usando o módulo csv para ler o arquivo CSV
                decoded_file = file.read().decode('ISO-8859-1')  # Mudança aqui
                csv_reader = csv.DictReader(decoded_file.splitlines())

                # Exibindo as chaves do CSV para depuração
                headers = csv_reader.fieldnames  # Exibe as colunas do arquivo CSV
                print("Cabeçalhos encontrados:", headers)

                for row in csv_reader:
                    # Verifique o conteúdo do CSV antes de criar os objetos
                    print(row)

                    # Verifique se 'Nome de Guerra' está presente nas colunas
                    if 'Nome de Guerra' in row:
                        try:
                            # Criação do objeto Policial
                            policial = Policial.objects.create(
                                nome_guerra=row['Nome de Guerra'],
                                posto_grad=row['Posto/Graduação'],
                                quadro=row['Quadro'],
                                numero_barra=row['Número/Barra'],
                                nome_completo=row['Nome Completo'],
                                campo_juncao=row['Campo de Junção'],
                                upm_classificado=row['UPM Classificado'],
                                upm_servindo=row['UPM Servindo'],
                                situacao=row['Situação'],
                                atividade=row['Atividade'],
                                destino=row['Destino'],
                                local=row['Local'],
                                comportamento=row['Comportamento'],
                                camiseta=row['Camiseta'],
                                gandola=row['Gandola'],
                                calca=row['Calça'],
                                pe=row['Pé'],
                                cobertura=row['Cobertura'],
                                inclusao=row['Data de Inclusão'],
                                data_promocao_cabo=row['Data Promoção Cabo'],
                                data_promocao_3_sargento=row['Data Promoção 3º Sargento'],
                                data_promocao_2_sargento=row['Data Promoção 2º Sargento'],
                                data_promocao_1_sargento=row['Data Promoção 1º Sargento'],
                                data_promocao_subtenente=row['Data Promoção Subtenente'],
                                data_promocao_2_tenente=row['Data Promoção 2º Tenente'],
                                data_promocao_1_tenente=row['Data Promoção 1º Tenente'],
                                data_promocao_capitao=row['Data Promoção Capitão'],
                                data_promocao_major=row['Data Promoção Major'],
                                data_promocao_tenente_coronel=row['Data Promoção Tenente-Coronel'],
                                data_promocao_coronel=row['Data Promoção Coronel'],
                                matricula=row['Matrícula'],
                                id_ci_pmma=row['ID CI PMMA'],
                                cpf=row['CPF'],
                                nascimento=row['Data de Nascimento'],
                                email=row['E-mail'],
                                cnh_registro=row['CNH Registro'],
                                cnh_validade=row['CNH Validade'],
                                categoria=row['Categoria'],
                                te_insc=row['Título Eleitor Inscrição'],
                                te_zona=row['Título Eleitor Zona'],
                                te_secao=row['Título Eleitor Seção'],
                                banco=row['Banco'],
                                agencia=row['Agência'],
                                conta_corrente=row['Conta Corrente'],
                                tel_celular=row['Telefone Celular'],
                                tel_residencia=row['Telefone Residência'],
                                endereco=row['Endereço'],
                                bairro=row['Bairro'],
                                municipio_end=row['Município Endereço'],
                                cep=row['CEP'],
                                altura=row['Altura'],
                                peso=row['Peso'],
                                cutis=row['Cútis'],
                                sangue=row['Tipo Sanguíneo'],
                                sexo=row['Sexo'],
                                pai=row['Nome do Pai'],
                                mae=row['Nome da Mãe'],
                                naturalidade=row['Naturalidade'],
                                estado_civil=row['Estado Civil'],
                                grau_instrucao=row['Grau de Instrução'],
                                curso=row['Curso'],
                                habilidades=row['Habilidades'],
                                idioma=row['Idioma'],
                                pasep=row['PASEP'],
                                ativo=row['Ativo'].strip() == 'Ativo' if row['Ativo'] else None)
                            policial.save()  # Salva o objeto Policial no banco de dados
                        except Exception as e:
                            # Captura qualquer erro ao tentar criar e salvar o
                            # objeto policial
                            print(
                                f"Erro ao criar o policial para a linha {
                                    row['Nome de Guerra']}: {e}")
                    else:
                        print("'Nome de Guerra' não encontrado na linha:", row)

                message = "Dados importados com sucesso!"
            except Exception as e:
                message = f"Erro ao importar o arquivo CSV: {e}"

        # Processamento de arquivos Excel (XLSX)
        elif file_type == 'excel':
            try:
                # Usando pandas para ler o arquivo Excel
                df = pd.read_excel(file)
                # Garantir que as colunas de data estejam no formato correto e
                # tratar valores inválidos
                df['Data de Inclusão'] = pd.to_datetime(
                    df['Data de Inclusão'], errors='coerce')
                df['Data de Nascimento'] = pd.to_datetime(
                    df['Data de Nascimento'], errors='coerce')
                df['Data Promoção Cabo'] = pd.to_datetime(
                    df['Data Promoção Cabo'], errors='coerce')
                df['Data Promoção 3º Sargento'] = pd.to_datetime(
                    df['Data Promoção 3º Sargento'], errors='coerce')
                # Repita para outras colunas de data
                df['Data Promoção 2º Sargento'] = pd.to_datetime(
                    df['Data Promoção 2º Sargento'], errors='coerce')
                df['Data Promoção 1º Sargento'] = pd.to_datetime(
                    df['Data Promoção 1º Sargento'], errors='coerce')
                df['Data Promoção Subtenente'] = pd.to_datetime(
                    df['Data Promoção Subtenente'], errors='coerce')
                df['Data Promoção 2º Tenente'] = pd.to_datetime(
                    df['Data Promoção 2º Tenente'], errors='coerce')
                df['Data Promoção 1º Tenente'] = pd.to_datetime(
                    df['Data Promoção 1º Tenente'], errors='coerce')
                df['Data Promoção Capitão'] = pd.to_datetime(
                    df['Data Promoção Capitão'], errors='coerce')
                df['Data Promoção Major'] = pd.to_datetime(
                    df['Data Promoção Major'], errors='coerce')
                df['Data Promoção Tenente-Coronel'] = pd.to_datetime(
                    df['Data Promoção Tenente-Coronel'], errors='coerce')
                df['Data Promoção Coronel'] = pd.to_datetime(
                    df['Data Promoção Coronel'], errors='coerce')

                # Substituindo valores NaT por uma data padrão (1900-01-01)
                df.fillna(pd.Timestamp('1900-01-01'), inplace=True)

                for _, row in df.iterrows():
                    try:
                        Policial.objects.create(
                            nome_guerra=row['Nome de Guerra'],
                            posto_grad=row['Posto/Graduação'],
                            quadro=row['Quadro'],
                            numero_barra=row['Número/Barra'],
                            nome_completo=row['Nome Completo'],
                            campo_juncao=row['Campo de Junção'],
                            upm_classificado=row['UPM Classificado'],
                            upm_servindo=row['UPM Servindo'],
                            situacao=row['Situação'],
                            atividade=row['Atividade'],
                            destino=row['Destino'],
                            local=row['Local'],
                            comportamento=row['Comportamento'],
                            camiseta=row['Camiseta'],
                            gandola=row['Gandola'],
                            calca=row['Calça'],
                            pe=row['Pé'],
                            cobertura=row['Cobertura'],
                            inclusao=row['Data de Inclusão'],
                            data_promocao_cabo=row['Data Promoção Cabo'],
                            data_promocao_3_sargento=row['Data Promoção 3º Sargento'],
                            data_promocao_2_sargento=row['Data Promoção 2º Sargento'],
                            data_promocao_1_sargento=row['Data Promoção 1º Sargento'],
                            data_promocao_subtenente=row['Data Promoção Subtenente'],
                            data_promocao_2_tenente=row['Data Promoção 2º Tenente'],
                            data_promocao_1_tenente=row['Data Promoção 1º Tenente'],
                            data_promocao_capitao=row['Data Promoção Capitão'],
                            data_promocao_major=row['Data Promoção Major'],
                            data_promocao_tenente_coronel=row['Data Promoção Tenente-Coronel'],
                            data_promocao_coronel=row['Data Promoção Coronel'],
                            matricula=row['Matrícula'],
                            id_ci_pmma=row['ID CI PMMA'],
                            cpf=row['CPF'],
                            nascimento=row['Data de Nascimento'],
                            email=row['E-mail'],
                            cnh_registro=row['CNH Registro'],
                            cnh_validade=row['CNH Validade'],
                            categoria=row['Categoria'],
                            te_insc=row['Título Eleitor Inscrição'],
                            te_zona=row['Título Eleitor Zona'],
                            te_secao=row['Título Eleitor Seção'],
                            banco=row['Banco'],
                            agencia=row['Agência'],
                            conta_corrente=row['Conta Corrente'],
                            tel_celular=row['Telefone Celular'],
                            tel_residencia=row['Telefone Residência'],
                            endereco=row['Endereço'],
                            bairro=row['Bairro'],
                            municipio_end=row['Município Endereço'],
                            cep=row['CEP'],
                            altura=row['Altura'],
                            peso=row['Peso'],
                            cutis=row['Cútis'],
                            sangue=row['Tipo Sanguíneo'],
                            sexo=row['Sexo'],
                            pai=row['Nome do Pai'],
                            mae=row['Nome da Mãe'],
                            naturalidade=row['Naturalidade'],
                            estado_civil=row['Estado Civil'],
                            grau_instrucao=row['Grau de Instrução'],
                            curso=row['Curso'],
                            habilidades=row['Habilidades'],
                            idioma=row['Idioma'],
                            pasep=row['PASEP'],
                            ativo=row['Ativo'].strip() == 'Ativo' if row['Ativo'] else None)
                    except Exception as e:
                        print(
                            f"Erro ao criar o policial para a linha {
                                row['Nome de Guerra']}: {e}")
                message = "Dados importados com sucesso!"
            except Exception as e:
                message = f"Erro ao importar o arquivo Excel: {e}"

        # Processamento de arquivos JSON
        elif file_type == 'json':
            try:
                # Usando o método json para carregar o arquivo JSON
                data = json.load(file)
                for item in data:
                    try:
                        policial = Policial.objects.create(
                            nome_guerra=item['Nome de Guerra'],
                            posto_grad=item['Posto/Graduação'],
                            quadro=item['Quadro'],
                            numero_barra=item['Número/Barra'],
                            nome_completo=item['Nome Completo'],
                            campo_juncao=item['Campo de Junção'],
                            upm_classificado=item['UPM Classificado'],
                            upm_servindo=item['UPM Servindo'],
                            situacao=item['Situação'],
                            atividade=item['Atividade'],
                            destino=item['Destino'],
                            local=item['Local'],
                            comportamento=item['Comportamento'],
                            camiseta=item['Camiseta'],
                            gandola=item['Gandola'],
                            calca=item['Calça'],
                            pe=item['Pé'],
                            cobertura=item['Cobertura'],
                            inclusao=item['Data de Inclusão'],
                            data_promocao_cabo=item['Data Promoção Cabo'],
                            data_promocao_3_sargento=item['Data Promoção 3º Sargento'],
                            data_promocao_2_sargento=item['Data Promoção 2º Sargento'],
                            data_promocao_1_sargento=item['Data Promoção 1º Sargento'],
                            data_promocao_subtenente=item['Data Promoção Subtenente'],
                            data_promocao_2_tenente=item['Data Promoção 2º Tenente'],
                            data_promocao_1_tenente=item['Data Promoção 1º Tenente'],
                            data_promocao_capitao=item['Data Promoção Capitão'],
                            data_promocao_major=item['Data Promoção Major'],
                            data_promocao_tenente_coronel=item['Data Promoção Tenente-Coronel'],
                            data_promocao_coronel=item['Data Promoção Coronel'],
                            matricula=item['Matrícula'],
                            id_ci_pmma=item['ID CI PMMA'],
                            cpf=item['CPF'],
                            nascimento=item['Data de Nascimento'],
                            email=item['E-mail'],
                            cnh_registro=item['CNH Registro'],
                            cnh_validade=item['CNH Validade'],
                            categoria=item['Categoria'],
                            te_insc=item['Título Eleitor Inscrição'],
                            te_zona=item['Título Eleitor Zona'],
                            te_secao=item['Título Eleitor Seção'],
                            banco=item['Banco'],
                            agencia=item['Agência'],
                            conta_corrente=item['Conta Corrente'],
                            tel_celular=item['Telefone Celular'],
                            tel_residencia=item['Telefone Residência'],
                            endereco=item['Endereço'],
                            bairro=item['Bairro'],
                            municipio_end=item['Município Endereço'],
                            cep=item['CEP'],
                            altura=item['Altura'],
                            peso=item['Peso'],
                            cutis=item['Cútis'],
                            sangue=item['Tipo Sanguíneo'],
                            sexo=item['Sexo'],
                            pai=item['Nome do Pai'],
                            mae=item['Nome da Mãe'],
                            naturalidade=item['Naturalidade'],
                            estado_civil=item['Estado Civil'],
                            grau_instrucao=item['Grau de Instrução'],
                            curso=item['Curso'],
                            habilidades=item['Habilidades'],
                            idioma=item['Idioma'],
                            pasep=item['PASEP'],
                            ativo=item['Ativo'],
                            # Acessando a coluna 'Ativo' corretamente
                        )
                    except Exception as e:
                        print(
                            f"Erro ao criar o policial para o item {
                                item['Nome de Guerra']}: {e}")
                message = "Dados importados com sucesso!"
            except Exception as e:
                message = f"Erro ao importar o arquivo JSON: {e}"

        else:
            message = "Formato de arquivo inválido."

        return render(request,
                      'policiais/importar_dados/importar_dados.html',
                      {'message': message})

    print("Acessando a view de importação de dados")  # Debug
    return render(request, 'policiais/importar_dados/importar_dados.html')


@login_required
def exportar_militares(request):
    try:
        # 1. Definir a ordem personalizada dos postos
        ordem_postos = [
            'CEL',
            'TC',
            'MAJ',
            'CAP',
            '2º TEN',
            '1º TEN',
            '1º SGT',
            '2º SGT',
            '3º SGT',
            'CB',
            'SD']

        # 2. Criar uma função para mapear os postos para números, de acordo com
        # a ordem desejada
        def ordenar_posto(posto):
            try:
                return ordem_postos.index(posto)
            except ValueError:
                # Para postos que não estão na lista, colocar no final
                return len(ordem_postos)

        # 3. Buscar os dados do banco e ordenar com base na função
        # personalizada
        policiais = Policial.objects.all()
        policiais = sorted(
            policiais,
            key=lambda x: ordenar_posto(
                x.posto_grad))

        # 4. Criar o workbook do Excel
        wb = Workbook()
        ws = wb.active
        ws.title = "Policiais Militares"

        # 5. Adicionar cabeçalhos
        headers = [
            'Posto/Graduação',
            'Quadro',
            'Número/Barra',
            'Nome de Guerra',
            'Nome Completo',
            'Campo de Junção',
            'UPM Classificado',
            'UPM Servindo',
            'Situação',
            'Atividade',
            'Destino',
            'Local',
            'Comportamento',
            'Camiseta',
            'Gandola',
            'Calça',
            'Pé',
            'Cobertura',
            'Data de Inclusão',
            'Data Promoção Cabo',
            'Data Promoção 3º Sargento',
            'Data Promoção 2º Sargento',
            'Data Promoção 1º Sargento',
            'Data Promoção Subtenente',
            'Data Promoção 2º Tenente',
            'Data Promoção 1º Tenente',
            'Data Promoção Capitão',
            'Data Promoção Major',
            'Data Promoção Tenente-Coronel',
            'Data Promoção Coronel',
            'Matrícula',
            'ID CI PMMA',
            'CPF',
            'Data de Nascimento',
            'E-mail',
            'CNH Registro',
            'CNH Validade',
            'Categoria',
            'Título Eleitor Inscrição',
            'Título Eleitor Zona',
            'Título Eleitor Seção',
            'Banco',
            'Agência',
            'Conta Corrente',
            'Telefone Celular',
            'Telefone Residência',
            'Endereço',
            'Bairro',
            'Município Endereço',
            'CEP',
            'Altura',
            'Peso',
            'Cútis',
            'Tipo Sanguíneo',
            'Sexo',
            'Nome do Pai',
            'Nome da Mãe',
            'Naturalidade',
            'Estado Civil',
            'Grau de Instrução',
            'Curso',
            'Habilidades',
            'Idioma',
            'PASEP',
            'Ativo']

        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal='center')

        # 6. Adicionar dados
        for row_num, policial in enumerate(policiais, 2):
            ws.cell(row=row_num, column=1, value=policial.posto_grad or '')
            ws.cell(row=row_num, column=2, value=policial.quadro or '')
            ws.cell(row=row_num, column=3,
                    value=f"{policial.numero_barra or ''}/{policial.barra or ''}")
            ws.cell(row=row_num, column=4, value=policial.nome_guerra or '')
            ws.cell(row=row_num, column=5, value=policial.nome_completo or '')
            ws.cell(row=row_num, column=6, value=policial.campo_juncao or '')
            ws.cell(
                row=row_num,
                column=7,
                value=policial.upm_classificado or '')
            ws.cell(row=row_num, column=8, value=policial.upm_servindo or '')
            ws.cell(row=row_num, column=9, value=policial.situacao or '')
            ws.cell(row=row_num, column=10, value=policial.atividade or '')
            ws.cell(row=row_num, column=11, value=policial.destino or '')
            ws.cell(row=row_num, column=12, value=policial.local or '')
            ws.cell(row=row_num, column=13, value=policial.comportamento or '')
            ws.cell(row=row_num, column=14, value=policial.camiseta or '')
            ws.cell(row=row_num, column=15, value=policial.gandola or '')
            ws.cell(row=row_num, column=16, value=policial.calca or '')
            ws.cell(row=row_num, column=17, value=policial.pe or '')
            ws.cell(row=row_num, column=18, value=policial.cobertura or '')
            ws.cell(row=row_num, column=19, value=policial.inclusao or '')

            # Dados de promoção
            ws.cell(
                row=row_num,
                column=20,
                value=policial.data_promocao_cabo or '')
            ws.cell(
                row=row_num,
                column=21,
                value=policial.data_promocao_3_sargento or '')
            ws.cell(
                row=row_num,
                column=22,
                value=policial.data_promocao_2_sargento or '')
            ws.cell(
                row=row_num,
                column=23,
                value=policial.data_promocao_1_sargento or '')
            ws.cell(
                row=row_num,
                column=24,
                value=policial.data_promocao_subtenente or '')
            ws.cell(
                row=row_num,
                column=25,
                value=policial.data_promocao_2_tenente or '')
            ws.cell(
                row=row_num,
                column=26,
                value=policial.data_promocao_1_tenente or '')
            ws.cell(
                row=row_num,
                column=27,
                value=policial.data_promocao_capitao or '')
            ws.cell(
                row=row_num,
                column=28,
                value=policial.data_promocao_major or '')
            ws.cell(
                row=row_num,
                column=29,
                value=policial.data_promocao_tenente_coronel or '')
            ws.cell(
                row=row_num,
                column=30,
                value=policial.data_promocao_coronel or '')

            # Dados adicionais
            ws.cell(row=row_num, column=31, value=policial.matricula or '')
            ws.cell(row=row_num, column=32, value=policial.id_ci_pmma or '')
            ws.cell(row=row_num, column=33, value=policial.cpf or '')
            ws.cell(row=row_num, column=34, value=policial.nascimento or '')
            ws.cell(row=row_num, column=35, value=policial.email or '')
            ws.cell(row=row_num, column=36, value=policial.cnh_registro or '')
            ws.cell(row=row_num, column=37, value=policial.cnh_validade or '')
            ws.cell(row=row_num, column=38, value=policial.categoria or '')
            ws.cell(row=row_num, column=39, value=policial.te_insc or '')
            ws.cell(row=row_num, column=40, value=policial.te_zona or '')
            ws.cell(row=row_num, column=41, value=policial.te_secao or '')
            ws.cell(row=row_num, column=42, value=policial.banco or '')
            ws.cell(row=row_num, column=43, value=policial.agencia or '')
            ws.cell(
                row=row_num,
                column=44,
                value=policial.conta_corrente or '')
            ws.cell(row=row_num, column=45, value=policial.tel_celular or '')
            ws.cell(
                row=row_num,
                column=46,
                value=policial.tel_residencia or '')
            ws.cell(row=row_num, column=47, value=policial.endereco or '')
            ws.cell(row=row_num, column=48, value=policial.bairro or '')
            ws.cell(row=row_num, column=49, value=policial.municipio_end or '')
            ws.cell(row=row_num, column=50, value=policial.cep or '')
            ws.cell(row=row_num, column=51, value=policial.altura or '')
            ws.cell(row=row_num, column=52, value=policial.peso or '')
            ws.cell(row=row_num, column=53, value=policial.cutis or '')
            ws.cell(row=row_num, column=54, value=policial.sangue or '')
            ws.cell(row=row_num, column=55, value=policial.sexo or '')
            ws.cell(row=row_num, column=56, value=policial.pai or '')
            ws.cell(row=row_num, column=57, value=policial.mae or '')
            ws.cell(row=row_num, column=58, value=policial.naturalidade or '')
            ws.cell(row=row_num, column=59, value=policial.estado_civil or '')
            ws.cell(
                row=row_num,
                column=60,
                value=policial.grau_instrucao or '')
            ws.cell(row=row_num, column=61, value=policial.curso or '')
            ws.cell(row=row_num, column=62, value=policial.habilidades or '')
            ws.cell(row=row_num, column=63, value=policial.idioma or '')
            ws.cell(row=row_num, column=64, value=policial.pasep or '')
            ws.cell(
                row=row_num,
                column=65,
                value='Ativo' if policial.ativo else 'Inativo')

        # 7. Ajustar largura das colunas
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except BaseException:
                    pass
            adjusted_width = (max_length + 2)
            ws.column_dimensions[column_letter].width = adjusted_width

        # 8. Criar resposta HTTP
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = 'attachment; filename="policiais_militares.xlsx"'

        # 9. Salvar workbook na resposta
        wb.save(response)
        return response

    except Exception as e:
        # Em caso de erro, retornar uma resposta de erro
        return HttpResponse(f"Erro ao exportar dados: {str(e)}", status=500)


###########################################################
############# VIEWS DE RELATÓRIOS E CONSULTAS #############
###########################################################

# 01 RELATÓRIO DE SITUAÇÃO ***********************************************
@login_required
def relatorio_situacao(request):
    # Definir as opções de situação diretamente do modelo (se estiverem
    # armazenadas lá)
    situacao_choices = Policial.SITUACAO_CHOICES  # Usando as choices do modelo

    # Obter parâmetros de filtro
    situacao = request.GET.get('situacao', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os dados de policiais com base nos parâmetros
    militares = Policial.objects.all()

    if situacao:
        militares = militares.filter(situacao=situacao)
    if data_inicio:
        militares = militares.filter(data_atualizacao__gte=data_inicio)
    if data_fim:
        militares = militares.filter(data_atualizacao__lte=data_fim)

    # Passar os dados para o template
    return render(request, 'relatorio/por_situacao/relatorio_situacao.html', {
        'militares': militares,
        'situacao_choices': situacao_choices,  # Passando as opções para o template
    })

@login_required
def exportar_docx_relatorio_situacao(request):
    # Obter parâmetros de filtro
    situacao = request.GET.get('situacao', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os dados de policiais com base nos parâmetros
    militares = Policial.objects.all()

    if situacao:
        militares = militares.filter(situacao=situacao)
    if data_inicio:
        militares = militares.filter(data_atualizacao__gte=data_inicio)
    if data_fim:
        militares = militares.filter(data_atualizacao__lte=data_fim)

    # Carregar o template do relatório DOCX
    doc = DocxTemplate('policiais/relatorio.docx')

    # Preparar os dados para o template
    dados_relatorio = []
    for militar in militares:
        dados_relatorio.append({
            'posto_grad': militar.posto_grad,
            'nome_guerra': militar.nome_guerra,
            'quadro': militar.quadro,
            'situacao': militar.situacao,
            'upm': militar.upm,
        })


    # Preencher o template com os dados
    context = {
        'dados': dados_relatorio,
        'data_atual': timezone.localtime(timezone.now()).strftime('%d/%m/%Y'),  # Corrigido
    }
    print ('context', context)
    # Preencher o template com os dados
    doc.render(context)

    # Salvar o documento gerado em memória
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
    response['Content-Disposition'] = f'attachment; filename=relatorio_situacao_{datetime.datetime.now().strftime("%Y%m%d")}.docx'
    
    # Salvar e retornar o arquivo
    doc.save(response)
    return response


def exportar_relatorio_situacao_csv(request):
    # Obter parâmetros de filtro
    situacao = request.GET.get('situacao', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os policiais com base nos parâmetros
    policiais = Policial.objects.all()

    if situacao:
        policiais = policiais.filter(situacao=situacao)
    if data_inicio:
        policiais = policiais.filter(data_atualizacao__gte=data_inicio)
    if data_fim:
        policiais = policiais.filter(data_atualizacao__lte=data_fim)

    # Criar uma resposta HTTP com conteúdo tipo CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="relatorio_situacao.csv"'

    # Criar o escritor de CSV
    writer = csv.writer(response)
    writer.writerow(['Nome', 'Matrícula', 'Situação',
                    'Data de Atualização'])  # Cabeçalho do CSV

    # Escrever os dados no CSV
    for policial in policiais:
        writer.writerow([policial.nome, policial.matricula,
                        policial.situacao, policial.data_atualizacao])

    return response


def exportar_relatorio_situacao_pdf(request):
    # Obter parâmetros de filtro
    situacao = request.GET.get('situacao', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os policiais com base nos parâmetros
    policiais = Policial.objects.all()

    if situacao:
        policiais = policiais.filter(situacao=situacao)
    if data_inicio:
        policiais = policiais.filter(data_atualizacao__gte=data_inicio)
    if data_fim:
        policiais = policiais.filter(data_atualizacao__lte=data_fim)

    # Criar uma resposta HTTP com conteúdo tipo PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="relatorio_situacao.pdf"'

    # Criar o PDF
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter  # Agora 'letter' está definido

    # Adicionar título
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, height - 50, "Relatório de Situação")

    # Adicionar cabeçalho da tabela
    p.setFont("Helvetica-Bold", 12)
    y_position = height - 100
    p.drawString(50, y_position, "Nome")
    p.drawString(150, y_position, "Matrícula")
    p.drawString(250, y_position, "Situação")
    p.drawString(350, y_position, "Data de Atualização")

    # Adicionar dados dos policiais
    p.setFont("Helvetica", 10)
    y_position -= 20
    for policial in policiais:
        if y_position < 50:
            p.showPage()  # Cria uma nova página se necessário
            y_position = height - 50  # Reinicia a posição para o topo da página
            p.setFont("Helvetica-Bold", 12)
            p.drawString(50, y_position, "Nome")
            p.drawString(150, y_position, "Matrícula")
            p.drawString(250, y_position, "Situação")
            p.drawString(350, y_position, "Data de Atualização")
            y_position -= 20
            p.setFont("Helvetica", 10)

        # Adiciona os dados dos policiais
        p.drawString(50, y_position, policial.nome_guerra or '')
        p.drawString(150, y_position, policial.matricula or '')
        p.drawString(250, y_position, policial.situacao or '')
        # p.drawString(350, y_position, str(policial.data_atualizacao)
                    #  if policial.data_atualizacao else '')

        y_position -= 20  # Move para a próxima linha

    # Salva o PDF
    p.save()

    return response

# 02 RELATÓRIO DE POSTO *******************************************************


@login_required
def relatorio_posto(request):
    posto_choices = Policial.POSTO_GRADUACAO_CHOICES
    graduacao_choices = Policial.QUADRO_CHOICES

    posto = request.GET.get('posto', '')
    graduacao = request.GET.get('graduacao', '')

    militares = Policial.objects.all()

    if posto:
        militares = militares.filter(posto_grad=posto)
    if graduacao:
        militares = militares.filter(quadro=graduacao)

    # Verificando se os dados estão chegando corretamente
    print(f"Total de militares encontrados: {militares.count()}")
    for militar in militares[:5]:  # Mostrar apenas os primeiros 5 para debug
        print(
            f"ID: {
                militar.id} | Nome Guerra: {
                militar.nome_guerra} | Posto/Graduação: {
                militar.posto_grad}")

    return render(request,
                  'relatorio/por_posto_graduacao/relatorio_posto.html',
                  {'militares': militares,
                   'posto_choices': posto_choices,
                   'graduacao_choices': graduacao_choices,
                   })


@login_required
def exportar_relatorio_posto_csv(request):
    # Obter parâmetros de filtro
    situacao = request.GET.get('situacao', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os policiais com base nos parâmetros
    # Aqui estava 'Militar', alterado para 'Policial'
    policiais = Policial.objects.all()

    if situacao:
        policiais = policiais.filter(situacao=situacao)
    if data_inicio:
        policiais = policiais.filter(data_atualizacao__gte=data_inicio)
    if data_fim:
        policiais = policiais.filter(data_atualizacao__lte=data_fim)

    # Criar uma resposta HTTP com conteúdo tipo CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="relatorio_situacao.csv"'

    # Criar o escritor de CSV
    writer = csv.writer(response)
    writer.writerow(['Nome', 'Matrícula', 'Situação',
                    'Data de Atualização'])  # Cabeçalho do CSV

    # Escrever os dados no CSV
    for policial in policiais:
        writer.writerow([policial.nome, policial.matricula,
                        policial.situacao, policial.data_atualizacao])

    return response


@login_required
def exportar_relatorio_posto_pdf(request):
    # Obter parâmetros de filtro
    posto_grad = request.GET.get('posto_grad', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os policiais com base nos parâmetros
    policiais = Policial.objects.all()

    if posto_grad:
        policiais = policiais.filter(posto_grad=posto_grad)
    if data_inicio:
        policiais = policiais.filter(inclusao__gte=data_inicio)
    if data_fim:
        policiais = policiais.filter(inclusao__lte=data_fim)

    # Criar uma resposta HTTP com conteúdo tipo PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="relatorio_posto.pdf"'

    # Criar o PDF
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    # Adicionar título
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, height - 50, "Relatório por Posto/Graduação")

    # Adicionar cabeçalho da tabela
    p.setFont("Helvetica-Bold", 12)
    y_position = height - 100
    p.drawString(50, y_position, "Nome de Guerra")
    p.drawString(200, y_position, "Posto/Graduação")
    p.drawString(350, y_position, "Matrícula")
    p.drawString(450, y_position, "Data de Inclusão")

    # Adicionar dados dos policiais
    p.setFont("Helvetica", 10)
    y_position -= 20
    for policial in policiais:
        if y_position < 50:
            p.showPage()  # Cria uma nova página se necessário
            y_position = height - 50  # Reinicia a posição para o topo da página
            p.setFont("Helvetica-Bold", 12)
            p.drawString(50, y_position, "Nome de Guerra")
            p.drawString(200, y_position, "Posto/Graduação")
            p.drawString(350, y_position, "Matrícula")
            p.drawString(450, y_position, "Data de Inclusão")
            y_position -= 20
            p.setFont("Helvetica", 10)

        # Adiciona os dados dos policiais
        p.drawString(50, y_position, policial.nome_guerra or '')
        p.drawString(200, y_position, policial.posto_grad or '')
        p.drawString(350, y_position, policial.matricula or '')
        p.drawString(450, y_position, policial.inclusao.strftime(
            '%Y-%m-%d') if policial.inclusao else '')

        y_position -= 20  # Move para a próxima linha

    # Salva o PDF
    p.save()

    return response

# 03 RELATÓRIO POR QUADRO ************************************************


def relatorio_quadro(request):
    quadro_choices = Policial.QUADRO_CHOICES
    quadro = request.GET.get('quadro', '')

    militares = Policial.objects.all()

    if quadro:
        militares = militares.filter(quadro=quadro)

    # Debug: Verificar quantidade de militares
    print(f"Total de militares encontrados: {militares.count()}")

    return render(request, 'relatorio/quadro/relatorio_quadro.html', {
        'militares': militares,
        'quadro_choices': quadro_choices,
    })


@login_required
def exportar_relatorio_quadro_csv(request):
    # Obter parâmetros de filtro
    quadro = request.GET.get('quadro', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os policiais com base nos parâmetros
    policiais = Policial.objects.all()

    if quadro:
        policiais = policiais.filter(quadro=quadro)
    if data_inicio:
        policiais = policiais.filter(inclusao__gte=data_inicio)
    if data_fim:
        policiais = policiais.filter(inclusao__lte=data_fim)

    # Criar uma resposta HTTP com conteúdo tipo CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="relatorio_quadro.csv"'

    # Criar o escritor de CSV
    writer = csv.writer(response)
    writer.writerow(['Nome de Guerra', 'Posto/Graduação', 'Quadro',
                    'Matrícula', 'Data de Inclusão'])  # Cabeçalho do CSV
    # Escrever os dados no CSV
    for policial in policiais:
        writer.writerow([policial.nome_guerra,
                         policial.posto_grad,
                         policial.quadro,
                         policial.matricula,
                         policial.inclusao])
    return response


@login_required
def exportar_relatorio_quadro_pdf(request):
    # Obter parâmetros de filtro
    quadro = request.GET.get('quadro', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os policiais com base nos parâmetros
    policiais = Policial.objects.all()

    if quadro:
        policiais = policiais.filter(quadro=quadro)
    if data_inicio:
        policiais = policiais.filter(inclusao__gte=data_inicio)
    if data_fim:
        policiais = policiais.filter(inclusao__lte=data_fim)

    # Criar uma resposta HTTP com conteúdo tipo PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="relatorio_quadro.pdf"'

    # Criar o PDF
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    # Adicionar título
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, height - 50, "Relatório por Quadro")

    # Adicionar cabeçalho da tabela
    p.setFont("Helvetica-Bold", 12)
    y_position = height - 100
    p.drawString(50, y_position, "Nome de Guerra")
    p.drawString(200, y_position, "Posto/Graduação")
    p.drawString(350, y_position, "Quadro")
    p.drawString(450, y_position, "Matrícula")
    p.drawString(550, y_position, "Data de Inclusão")

    # Adicionar dados dos policiais
    p.setFont("Helvetica", 10)
    y_position -= 20
    for policial in policiais:
        if y_position < 50:
            p.showPage()  # Cria uma nova página se necessário
            y_position = height - 50  # Reinicia a posição para o topo da página
            p.setFont("Helvetica-Bold", 12)
            p.drawString(50, y_position, "Nome de Guerra")
            p.drawString(200, y_position, "Posto/Graduação")
            p.drawString(350, y_position, "Quadro")
            p.drawString(450, y_position, "Matrícula")
            p.drawString(550, y_position, "Data de Inclusão")
            y_position -= 20
            p.setFont("Helvetica", 10)
        # Adiciona os dados dos policiais
        p.drawString(50, y_position, policial.nome_guerra or '')
        p.drawString(200, y_position, policial.posto_grad or '')
        p.drawString(350, y_position, policial.quadro or '')
        p.drawString(450, y_position, policial.matricula or '')
        p.drawString(550, y_position, policial.inclusao.strftime(
            '%Y-%m-%d') if policial.inclusao else '')
        y_position -= 20  # Move para a próxima linha
    # Salva o PDF
    p.save()
    return response


# 04 RELATÓRIO POR UPM *******************************************************

@login_required
def relatorio_upm(request):
    # Acessando as choices do campo 'upm_classificado' no formulário
    # Obter as choices do formulário
    upm_classificado_choices = PolicialForm.base_fields['upm_classificado'].choices

    # Obter parâmetros de filtro
    upm_classificado = request.GET.get('upm_classificado', '')

    # Filtrar os dados de policiais com base no parâmetro 'upm_classificado'
    militares = Policial.objects.all()

    if upm_classificado:
        militares = militares.filter(upm_classificado=upm_classificado)

    # Passar os dados para o template
    return render(request, 'relatorio/upm/relatorio_upm.html', {
        'militares': militares,
        # Passando as choices para o template
        'upm_classificado_choices': upm_classificado_choices,
    })


@login_required
def exportar_relatorio_upm_csv(request):
    # Obter parâmetros de filtro
    upm_servindo = request.GET.get('upm_servindo', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os policiais com base nos parâmetros
    policiais = Policial.objects.all()

    if upm_servindo:
        policiais = policiais.filter(upm_servindo=upm_servindo)
    if data_inicio:
        policiais = policiais.filter(inclusao__gte=data_inicio)
    if data_fim:
        policiais = policiais.filter(inclusao__lte=data_fim)

    # Criar uma resposta HTTP com conteúdo tipo CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="relatorio_upm.csv"'

    # Criar o escritor de CSV
    writer = csv.writer(response)
    writer.writerow(['Nome de Guerra', 'Posto/Graduação',
                    'UPM Servindo', 'Matrícula', 'Data de Inclusão'])
    # Escrever os dados no CSV
    for policial in policiais:
        writer.writerow([policial.nome_guerra,
                         policial.posto_grad,
                         policial.upm_servindo,
                         policial.matricula,
                         policial.inclusao])
    return response


@login_required
def exportar_relatorio_upm_pdf(request):
    # Obter parâmetros de filtro
    upm_servindo = request.GET.get('upm_servindo', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtrar os policiais com base nos parâmetros
    policiais = Policial.objects.all()

    if upm_servindo:
        policiais = policiais.filter(upm_servindo=upm_servindo)
    if data_inicio:
        policiais = policiais.filter(inclusao__gte=data_inicio)
    if data_fim:
        policiais = policiais.filter(inclusao__lte=data_fim)

    # Criar uma resposta HTTP com conteúdo tipo PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="relatorio_upm.pdf"'

    # Criar o PDF
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    # Adicionar título
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, height - 50, "Relatório por UPM Servindo")

    # Adicionar cabeçalho da tabela
    p.setFont("Helvetica-Bold", 12)
    y_position = height - 100
    p.drawString(50, y_position, "Nome de Guerra")
    p.drawString(200, y_position, "Posto/Graduação")
    p.drawString(350, y_position, "UPM Servindo")
    p.drawString(450, y_position, "Matrícula")
    p.drawString(550, y_position, "Data de Inclusão")

    # Adicionar dados dos policiais
    p.setFont("Helvetica", 10)
    y_position -= 20
    for policial in policiais:
        if y_position < 50:
            p.showPage()  # Cria uma nova página se necessário
            y_position = height - 50  # Reinicia a posição para o topo da página
            p.setFont("Helvetica-Bold", 12)
            p.drawString(50, y_position, "Nome de Guerra")
            p.drawString(200, y_position, "Posto/Graduação")
            p.drawString(350, y_position, "UPM Servindo")
            p.drawString(450, y_position, "Matrícula")
            p.drawString(550, y_position, "Data de Inclusão")
            y_position -= 20
            p.setFont("Helvetica", 10)
        # Adiciona os dados dos policiais
        p.drawString(50, y_position, policial.nome_guerra or '')
        p.drawString(200, y_position, policial.posto_grad or '')
        p.drawString(350, y_position, policial.upm_servindo or '')
        p.drawString(450, y_position, policial.matricula or '')
        p.drawString(550, y_position, policial.inclusao.strftime(
            '%Y-%m-%d') if policial.inclusao else '')
        y_position -= 20  # Move para a próxima linha
    # Salva o PDF
    p.save()
    return response


##########################################################
##########################################################
##########################################################


# 05 ESTATISTICAS GERAIS *************************************************


@login_required
def estatisticas_gerais(request):
    # Obter parâmetros de filtro
    upm_filter = request.GET.get('upm', '')
    quadro_filter = request.GET.get('quadro', '')

    # Query base com filtros
    query = Q()
    if upm_filter:
        query &= Q(upm=upm_filter)
    if quadro_filter:
        query &= Q(quadro=quadro_filter)

    militares = Policial.objects.filter(query)

    # Cálculos estatísticos
    total_militares = militares.count()
    total_ativos = militares.filter(ativo=True).count()

    # Distribuição por sexo - garantir todas as chaves
    distribuicao_sexo = militares.values('sexo').annotate(total=Count('id'))
    sexo_dict = {'M': 0, 'F': 0, 'O': 0}  # Inicializar com zeros

    for item in distribuicao_sexo:
        if item['sexo'] in sexo_dict:
            sexo_dict[item['sexo']] = item['total']

    # Militares disponíveis (DISPONIVEL)
    disponiveis = militares.filter(situacao='DISPONIVEL').count()
    percentual_disponiveis = (
        disponiveis /
        total_ativos *
        100) if total_ativos > 0 else 0

    # Cálculo de idade
    hoje = date.today()
    idades = []
    for militar in militares.filter(nascimento__isnull=False):
        idade = hoje.year - militar.nascimento.year - (
            (hoje.month, hoje.day) < (militar.nascimento.month, militar.nascimento.day)
        )
        idades.append(idade)

    media_idade = sum(idades) / len(idades) if idades else 0
    idade_minima = min(idades) if idades else 0

    # Distribuição por posto/graduação
    distribuicao_posto = militares.values('posto_grad').annotate(
        total=Count('id')).order_by('-total')
    posto_labels = [item['posto_grad']
                    for item in distribuicao_posto if item['posto_grad']]
    posto_values = [item['total']
                    for item in distribuicao_posto if item['posto_grad']]

    # Distribuição por situação
    distribuicao_situacao = militares.values(
        'situacao').annotate(total=Count('id')).order_by('-total')
    situacao_labels = [
        dict(
            Policial.SITUACAO_CHOICES).get(
            item['situacao'],
            item['situacao']) for item in distribuicao_situacao if item['situacao']]
    situacao_values = [item['total']
                       for item in distribuicao_situacao if item['situacao']]

    # Detalhamento por UPM
    upm_detalhes = []
    upms = militares.values('upm').annotate(
        total=Count('id')).exclude(
        upm__isnull=True).exclude(
            upm='')

    for upm_item in upms:
        upm = upm_item['upm']
        upm_militares = militares.filter(upm=upm)
        total_upm = upm_item['total']

        # Oficiais (postos de TEN2 para cima)
        oficiais = upm_militares.filter(
            posto_grad__in=['TEN2', 'TEN1', 'CAP', 'MAJ', 'TC', 'CEL']
        ).count()

        # Praças (postos de SD até SUBTEN)
        pracas = upm_militares.filter(
            posto_grad__in=['SD', 'CB', '3º SGT', '2º SGT', '1º SGT', 'SUBTEN']
        ).count()

        disponiveis_upm = upm_militares.filter(situacao='DISPONIVEL').count()
        em_servico_upm = upm_militares.filter(situacao='EM_SERVICO').count()

        percentual_disponibilidade = (
            disponiveis_upm /
            total_upm *
            100) if total_upm > 0 else 0

        upm_detalhes.append({
            'upm': upm,
            'total': total_upm,
            'oficiais': oficiais,
            'pracas': pracas,
            'disponiveis': disponiveis_upm,
            'em_servico': em_servico_upm,
            'percentual_disponibilidade': round(percentual_disponibilidade, 1)
        })

    # Preparar dados para o template
    estatisticas = {
        'total_militares': total_militares,
        'total_ativos': total_ativos,
        'distribuicao_sexo': sexo_dict,  # Agora garantido ter M, F, O
        'disponiveis': disponiveis,
        'percentual_disponiveis': round(percentual_disponiveis, 1),
        'media_idade': round(media_idade, 1),
        'idade_minima': idade_minima,
        'distribuicao_posto': {
            'labels': posto_labels,
            'values': posto_values
        },
        'distribuicao_situacao': {
            'labels': situacao_labels,
            'values': situacao_values
        },
        'upm_detalhes': upm_detalhes
    }

    # Obter choices para os filtros
    upm_choices = Policial.objects.exclude(
        upm__isnull=True).exclude(
        upm='').values_list(
            'upm',
        flat=True).distinct()

    context = {
        'estatisticas': estatisticas,
        'upm_choices': upm_choices,
        'quadro_choices': Policial.QUADRO_CHOICES,
    }

    return render(
        request,
        'relatorio/estatisticas_gerais/estatisticas_gerais.html',
        context)


@login_required
def exportar_estatisticas_gerais_csv(request):
    # Obter os mesmos filtros da view principal
    upm_filter = request.GET.get('upm', '')
    quadro_filter = request.GET.get('quadro', '')

    query = Q()
    if upm_filter:
        query &= Q(upm=upm_filter)
    if quadro_filter:
        query &= Q(quadro=quadro_filter)

    militares = Policial.objects.filter(query)

    # Criar resposta CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="estatisticas_gerais.csv"'

    writer = csv.writer(response)

    # Escrever cabeçalhos
    writer.writerow(['RELATÓRIO DE ESTATÍSTICAS GERAIS'])
    writer.writerow(['Data de exportação', date.today().strftime('%d/%m/%Y')])
    writer.writerow([])

    # Estatísticas básicas
    total_militares = militares.count()
    total_ativos = militares.filter(ativo=True).count()

    writer.writerow(['ESTATÍSTICAS BÁSICAS'])
    writer.writerow(['Total de Militares', total_militares])
    writer.writerow(['Total de Ativos', total_ativos])
    writer.writerow(['Total de Inativos', total_militares - total_ativos])
    writer.writerow([])

    # Distribuição por sexo

    distribuicao_sexo = militares.values('sexo').annotate(total=Count('id'))

    writer.writerow(['DISTRIBUIÇÃO POR SEXO'])
    for item in distribuicao_sexo:
        sexo = dict(Policial.SEXO_CHOICES).get(item['sexo'], item['sexo'])
        writer.writerow([sexo, item['total']])
    writer.writerow([])

    # Distribuição por posto
    writer.writerow(['DISTRIBUIÇÃO POR POSTO/GRADUAÇÃO'])
    distribuicao_posto = militares.values('posto_grad').annotate(
        total=Count('id')).order_by('-total')
    for item in distribuicao_posto:
        posto = dict(
            Policial.POSTO_GRADUACAO_CHOICES).get(
            item['posto_grad'],
            item['posto_grad'])
        writer.writerow([posto, item['total']])
    writer.writerow([])

    # Distribuição por situação
    writer.writerow(['DISTRIBUIÇÃO POR SITUAÇÃO'])
    distribuicao_situacao = militares.values(
        'situacao').annotate(total=Count('id')).order_by('-total')
    for item in distribuicao_situacao:
        situacao = dict(
            Policial.SITUACAO_CHOICES).get(
            item['situacao'],
            item['situacao'])
        writer.writerow([situacao, item['total']])
    writer.writerow([])

    # Detalhamento por UPM
    writer.writerow(['DETALHAMENTO POR UPM'])
    writer.writerow(['UPM', 'Total', 'Oficiais', 'Praças',
                    'Disponíveis', 'Em Serviço', '% Disponibilidade'])

    upms = militares.values('upm').annotate(
        total=Count('id')).exclude(
        upm__isnull=True).exclude(
            upm='')
    for upm_item in upms:
        upm = upm_item['upm']
        upm_militares = militares.filter(upm=upm)

        oficiais = upm_militares.filter(
            posto_grad__in=['TEN2', 'TEN1', 'CAP', 'MAJ', 'TC', 'CEL']
        ).count()

        pracas = upm_militares.filter(
            posto_grad__in=['SD', 'CB', '3º SGT', '2º SGT', '1º SGT', 'SUBTEN']
        ).count()

        disponiveis_upm = upm_militares.filter(situacao='DISPONIVEL').count()
        em_servico_upm = upm_militares.filter(situacao='EM_SERVICO').count()

        percentual = (
            disponiveis_upm /
            upm_item['total'] *
            100) if upm_item['total'] > 0 else 0

        writer.writerow([
            upm,
            upm_item['total'],
            oficiais,
            pracas,
            disponiveis_upm,
            em_servico_upm,
            f'{percentual:.1f}%'
        ])

    return response


@login_required
def exportar_estatisticas_gerais_csv(request):
    # Obter dados estatísticos
    total_policiais = Policial.objects.count()
    total_ativos = Policial.objects.filter(ativo=True).count()
    total_inativos = Policial.objects.filter(ativo=False).count()

    # Criar uma resposta HTTP com conteúdo tipo CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="estatisticas_gerais.csv"'

    # Criar o escritor de CSV
    writer = csv.writer(response)
    writer.writerow(['Métrica', 'Valor'])
    writer.writerow(['Total de Policiais', total_policiais])
    writer.writerow(['Total de Policiais Ativos', total_ativos])
    writer.writerow(['Total de Policiais Inativos', total_inativos])
    return response


@login_required
def exportar_estatisticas_gerais_pdf(request):
    # Obter dados estatísticos
    total_policiais = Policial.objects.count()
    total_ativos = Policial.objects.filter(ativo=True).count()
    total_inativos = Policial.objects.filter(ativo=False).count()

    # Criar uma resposta HTTP com conteúdo tipo PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="estatisticas_gerais.pdf"'

    # Criar o PDF
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    # Adicionar título
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, height - 50, "Estatísticas Gerais")

    # Adicionar dados estatísticos
    p.setFont("Helvetica", 12)
    y_position = height - 100
    p.drawString(50, y_position, f"Total de Policiais: {total_policiais}")
    y_position -= 20
    p.drawString(50, y_position, f"Total de Policiais Ativos: {total_ativos}")
    y_position -= 20
    p.drawString(
        50,
        y_position,
        f"Total de Policiais Inativos: {total_inativos}")

    # Salva o PDF
    p.save()

    return response
###############################################

##############################################
############# VIEWS DE CONSULTAS #############
##############################################


@login_required
def consulta_avancada(request):
    # Recebe os parâmetros de busca via GET
    nome_guerra = request.GET.get('nome_guerra', '')
    matricula = request.GET.get('matricula', '')
    cpf = request.GET.get('cpf', '')
    situacao = request.GET.get('situacao', '')
    upm = request.GET.get('upm', '')

    # Filtra os policiais com base nos parâmetros recebidos
    policiais = Policial.objects.all()

    if nome_guerra:
        policiais = policiais.filter(nome_guerra__icontains=nome_guerra)
    if matricula:
        policiais = policiais.filter(matricula__icontains=matricula)
    if cpf:
        policiais = policiais.filter(cpf__icontains=cpf)
    if situacao:
        policiais = policiais.filter(situacao__icontains=situacao)
    if upm:
        policiais = policiais.filter(upm__icontains=upm)

    return render(request, 'consulta/consulta_avancada/consulta_avancada.html', {'policiais': policiais})

@login_required
def consulta_nome(request):
    nome_guerra = request.GET.get('nome_guerra', '')
    policiais = Policial.objects.filter(nome_guerra__icontains=nome_guerra)
    return render(request, 'policiais/consulta/por_nome_guerra.html', {'policiais': policiais})

@login_required
def consulta_matricula(request):
    matricula = request.GET.get('matricula', '')
    policiais = Policial.objects.filter(matricula__icontains=matricula)
    return render(request, 'policiais/consulta/por_matricula.html', {'policiais': policiais})

@login_required
def consulta_cpf(request):
    cpf = request.GET.get('cpf', '')
    policiais = Policial.objects.filter(cpf__icontains=cpf)
    return render(request, 'policiais/consulta/por_cpf.html', {'policiais': policiais})

##################################################
############# VIEWS DE CONFIGURAÇÕES #############
##################################################


@login_required
def gerenciar_usuarios(request):
    return render(request, 'configuracoes/usuarios.html')


@login_required
def perfis_acesso(request):
    return render(request, 'configuracoes/perfis.html')


@login_required
def opcoes_sistema(request):
    return render(request, 'configuracoes/sistema.html')


################################################
############# VIEWS DE UTILITÁRIOS #############
################################################

import json
from django.http import JsonResponse
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from .models import Policial
from datetime import datetime
import os
from decimal import Decimal  # Importando o tipo Decimal corretamente


@login_required
def backup_dados(request):
    if not request.user.is_superuser:
        raise PermissionDenied

    # Obter todos os policiais ou dados específicos
    policiais = Policial.objects.all()

    # Gerar o nome do arquivo com a data atual no formato YYYY-MM-DD
    data_atual = datetime.now().strftime("%Y-%m-%d")  # Formato: 2025-09-16
    nome_arquivo = f'backup_{data_atual}.json'  # Ex: backup_2025-09-16.json

    # Converter os dados para um formato serializável em JSON
    data = []
    for policial in policiais:
        policial_data = {
            field.name: (
                getattr(policial, field.name).isoformat() if isinstance(getattr(policial, field.name), (date, datetime)) 
                else float(getattr(policial, field.name)) if isinstance(getattr(policial, field.name), Decimal) 
                else getattr(policial, field.name)
            )
            for field in policial._meta.fields
        }
        data.append(policial_data)

    # Caminho para salvar o backup no diretório 'backups'
    backup_dir = os.path.join(os.getcwd(), 'backups')
    os.makedirs(backup_dir, exist_ok=True)

    # Caminho completo para o arquivo de backup
    backup_file_path = os.path.join(backup_dir, nome_arquivo)

    # Criar o arquivo JSON de backup
    with open(backup_file_path, 'w') as backup_file:
        json.dump(data, backup_file, indent=4)

    return JsonResponse({'status': 'success', 'message': f'Backup gerado com sucesso! Arquivo: {nome_arquivo}'})


@login_required
def visualizar_logs(request):
    return render(request, 'utilitarios/logs.html')


@login_required
def ajuda_documentacao(request):
    return render(request, 'utilitarios/ajuda.html')

###########################################
############# VIEWS DE PERFIL #############
###########################################


@login_required
def perfil_usuario(request):
    return render(request, 'perfil/usuario.html')


@login_required
def alterar_senha(request):
    return render(request, 'perfil/alterar_senha.html')


@login_required
def preferencias_usuario(request):
    return render(request, 'perfil/preferencias.html')


###########################################
################## LOGS ###################
###########################################



# # views.py
# from .models import Policial  # Certifique-se de importar o modelo
# import logging
# from django.http import HttpResponse
# from django.contrib.auth.decorators import login_required
# from django.contrib.auth.signals import user_logged_in, user_logged_out
# from django.dispatch import receiver

# # Criação do logger
# logger = logging.getLogger(__name__)

# @login_required
# def create_police_record(request):
#     try:
#         # Exemplo: Supondo que você tenha um ID do policial para editar
#         policial_id = request.POST.get('policial_id')
        
#         if policial_id:
#             policial = Policial.objects.get(id=policial_id)  # Recuperando o policial com o ID fornecido
#             # Log da edição
#             logger.info(f"Usuário {request.user.username} editou o registro de policial com ID {policial.id}.")
#         else:
#             # Caso você esteja criando um policial
#             policial = Policial.objects.create(
#                 nome_guerra=request.POST['nome_guerra'],
#                 numero_barra=request.POST['numero_barra'],
#                 # Adicione os outros campos conforme necessário
#             )
#             logger.info(f"Usuário {request.user.username} criou um novo policial com ID {policial.id}.")

#         return HttpResponse("Registro criado com sucesso!")

#     except Policial.DoesNotExist:
#         logger.error("Erro: Policial não encontrado.")
#         return HttpResponse("Policial não encontrado.", status=404)
#     except Exception as e:
#         logger.error(f"Erro ao criar ou editar registro de policial: {e}")
#         return HttpResponse("Erro ao criar ou editar o registro.", status=500)

# @receiver(user_logged_in)
# def log_user_login(sender, request, user, **kwargs):
#     logger.info(f"Usuário {user.username} fez login em {request.META['REMOTE_ADDR']}.")

# @receiver(user_logged_out)
# def log_user_logout(sender, request, user, **kwargs):
#     logger.info(f"Usuário {user.username} fez logout.")

# # views.py
# # policiais/views.py
# from django.shortcuts import render, get_object_or_404
# from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
# from django.views.generic import ListView
# from .models import Policial, AuditLog

# class PolicialAuditLogView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
#     model = AuditLog
#     template_name = 'utilitarios/logs_do_sistema/policial_audit_log.html'
#     context_object_name = 'audit_logs'
#     permission_required = 'policiais.view_auditlog'
#     paginate_by = 20
    
#     def get_queryset(self):
#         # Verifica se policial_id foi passado na URL
#         policial_id = self.kwargs.get('policial_id')
        
#         if policial_id:
#             # Filtra logs apenas para o policial específico
#             return AuditLog.objects.filter(
#                 modelo='Policial', 
#                 objeto_id=policial_id
#             ).select_related('usuario').order_by('-timestamp')
#         else:
#             # Retorna todos os logs (ou pode adicionar outros filtros)
#             return AuditLog.objects.all().select_related('usuario').order_by('-timestamp')
    
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
        
#         # Adiciona o policial ao contexto apenas se policial_id foi fornecido
#         policial_id = self.kwargs.get('policial_id')
#         if policial_id:
#             context['policial'] = get_object_or_404(Policial, id=policial_id)
        
#         return context