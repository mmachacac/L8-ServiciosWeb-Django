from django.urls import path

from . import views


urlpatterns = [
    path('categorias/', views.CategoriaListCreateView.as_view(), name='categoria-list'),
    path('categorias/<int:pk>/', views.CategoriaDetailView.as_view(), name='categoria-detail'),
    path('productos/', views.ProductoListCreateView.as_view(), name='producto-list'),
    path('productos/protegido/', views.ProductoProtegidoView.as_view(), name='producto-protegido'),
    path('productos/<int:pk>/', views.ProductoDetailView.as_view(), name='producto-detail'),
]
