from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_livros, name='listar_livros'),
    path('criar/', views.criar_livro, name='criar_livro'),
    path('lido/<int:pk>/', views.marcar_lido, name='marcar_lido'),
    path('excluir/<int:pk>/', views.excluir_livro, name='excluir_livro'),
]