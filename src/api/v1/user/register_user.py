from rest_framework import generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView

from projects.models import User
from projects.serializers.user import (
    CustomTokenObtainPairSerializer,
    UserRegisterSerializer,
)


class RegisterUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [permissions.AllowAny]


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
