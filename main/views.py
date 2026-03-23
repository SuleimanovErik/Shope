from rest_framework import generics, viewsets, permissions
from .models import Category, Product
from .serializers import RegisterSerializer, CategorySerializer, ProductSerializer

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer


# Категории
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]


# Товары
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]