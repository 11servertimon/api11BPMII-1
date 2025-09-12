import logging
from threading import local

_thread_locals = local()

def get_current_user():
    return getattr(_thread_locals, 'user', None)

class UserLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.logger = logging.getLogger('custom')

    def __call__(self, request):
        _thread_locals.user = request.user if request.user.is_authenticated else None
        
        response = self.get_response(request)
        
        # Limpa o usuário após a requisição
        _thread_locals.user = None
        
        return response

class UserFilter(logging.Filter):
    def filter(self, record):
        user = get_current_user()
        if user:
            record.user = f"{user.username} (ID: {user.id})"
        else:
            record.user = "Anonymous"
        return True