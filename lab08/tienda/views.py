from rest_framework.authentication import BasicAuthentication
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Categoria, Producto
from .serializers import CategoriaSerializer, ProductoSerializer

class CategoriaListCreateView(ListCreateAPIView):
    queryset = Categoria.objects.order_by('pk')
    serializer_class = CategoriaSerializer
    authentication_classes = []
    permission_classes = [AllowAny]

class CategoriaDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    authentication_classes = []
    permission_classes = [AllowAny]

class ProductoListCreateView(ListCreateAPIView):
    queryset = Producto.objects.order_by('pk')
    serializer_class = ProductoSerializer
    authentication_classes = []
    permission_classes = [AllowAny]

class ProductoDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    authentication_classes = []
    permission_classes = [AllowAny]

class ProductoProtegidoView(ProductoListCreateView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'head', 'options']
