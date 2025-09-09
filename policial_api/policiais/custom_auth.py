from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import UserProfile


class CustomTokenObtainPairView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        
        if response.status_code == 200:
            # Obter o usuário do serializer validado
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.user
            
            try:
                profile = UserProfile.objects.get(user=user)
                response.data['must_change_password'] = profile.must_change_password
            except UserProfile.DoesNotExist:
                # Se não existir perfil, considerar que não precisa trocar senha
                response.data['must_change_password'] = False
        
        return response