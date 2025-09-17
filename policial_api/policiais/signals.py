import json
import threading
from datetime import date, datetime

from django.contrib.auth import get_user
from django.contrib.auth.models import User
from django.core.serializers import serialize
from django.core.serializers.json import DjangoJSONEncoder
from django.db.models.signals import post_delete, post_save, pre_save
from django.dispatch import receiver
from django.http import HttpRequest
from django.utils import timezone
from django.utils.functional import SimpleLazyObject

from .models import AuditLog, Policial

# Variável global para armazenar o endereço IP
_thread_locals = threading.local()


def get_current_request():
    return getattr(_thread_locals, "request", None)


def get_current_user():
    request = get_current_request()
    if request and hasattr(request, "user"):
        return request.user
    return None


def get_client_ip(request):
    if request is None:
        return None
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0]
    else:
        ip = request.META.get("REMOTE_ADDR")
    return ip


# Função para serializar datetime em formato ISO 8601 - CORRIGIDA
def datetime_serializer(obj):
    if hasattr(obj, "isoformat"):
        return obj.isoformat()
    elif isinstance(obj, (datetime, date)):
        return obj.isoformat()
    elif hasattr(obj, "strftime"):
        return obj.strftime("%Y-%m-%d %H:%M:%S")
    raise TypeError(f"Type {type(obj)} not serializable")


class ThreadLocalMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        _thread_locals.request = request
        response = self.get_response(request)
        if hasattr(_thread_locals, "request"):
            del _thread_locals.request
        return response


@receiver(pre_save)
def capturar_estado_anterior(sender, instance, **kwargs):
    if sender.__name__ == "AuditLog":
        return

    try:
        if instance.pk:
            instance._old_instance = sender.objects.get(pk=instance.pk)
        else:
            instance._old_instance = None
    except sender.DoesNotExist:
        instance._old_instance = None


@receiver(post_save)
def log_save(sender, instance, created, **kwargs):
    # Ignora saves do próprio modelo AuditLog para evitar loop infinito
    if sender.__name__ == "AuditLog":
        return

    acao = "C" if created else "U"

    # Obter usuário atual
    user = get_current_user()
    if user and user.is_anonymous:
        user = None

    # Obter endereço IP
    request = get_current_request()
    ip = get_client_ip(request) if request else None

    # Preparar alterações
    alteracoes = None
    if not created and hasattr(instance, "_old_instance") and instance._old_instance:
        # Serializar estados antigo e novo
        old_data = serialize("python", [instance._old_instance])[0]["fields"]
        new_data = serialize("python", [instance])[0]["fields"]

        # Identificar mudanças
        changes = {}
        for field in old_data.keys():
            if old_data[field] != new_data[field]:
                changes[field] = {"de": old_data[field], "para": new_data[field]}

        if changes:
            try:
                # Usar o datetime_serializer para garantir que as datas sejam serializáveis
                alteracoes = json.dumps(
                    changes, default=datetime_serializer, ensure_ascii=False
                )
            except Exception as e:
                # Em caso de erro na serialização, logar o erro e continuar
                print(f"Erro na serialização JSON: {e}")
                alteracoes = json.dumps(
                    {"erro_serializacao": str(e)}, ensure_ascii=False
                )

    # Criar log de auditoria
    AuditLog.objects.create(
        modelo=sender.__name__,
        objeto_id=instance.pk,
        acao=acao,
        alteracoes=alteracoes,
        usuario=user,
        endereco_ip=ip,
    )

    # Limpar instância antiga
    if hasattr(instance, "_old_instance"):
        del instance._old_instance


@receiver(post_delete)
def log_delete(sender, instance, **kwargs):
    if sender.__name__ == "AuditLog":
        return

    # Obter usuário atual
    user = get_current_user()
    if user and user.is_anonymous:
        user = None

    # Obter endereço IP
    request = get_current_request()
    ip = get_client_ip(request) if request else None

    # Serializar dados excluídos
    deleted_data = serialize("python", [instance])[0]["fields"]

    # Criar log de auditoria
    AuditLog.objects.create(
        modelo=sender.__name__,
        objeto_id=instance.pk,
        acao="D",
        alteracoes=json.dumps(
            {"dados_excluidos": deleted_data},
            default=datetime_serializer,
            ensure_ascii=False,
        ),
        usuario=user,
        endereco_ip=ip,
    )
