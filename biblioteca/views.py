from django.shortcuts import render, redirect, get_object_or_404
from .models import Livro

# Listar os livros
def listar_livros(request):
    livros = Livro.objects.all()
    return render(request, 'biblioteca/lista.html', {'livros': livros})

# Criar um novo livro (POST)
def criar_livro(request):
    if request.method == "POST":
        titulo_form = request.POST.get('titulo')
        autor_form = request.POST.get('autor')
        Livro.objects.create(titulo=titulo_form, autor=autor_form)
    return redirect('listar_livros')

# Atualizar para lido (Update)
def marcar_lido(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    livro.lido = True
    livro.save()
    return redirect('listar_livros')

# Deletar livro (Delete)
def excluir_livro(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    livro.delete()
    return redirect('listar_livros')
