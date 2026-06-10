from django.shortcuts import render
from .models import Post

def lista_posts(request):
    # Busca todos os posts no banco de dados, ordenando pelos mais recentes
    posts = Post.objects.all().order_by('-data_criacao')
    
    # Envia os posts para o arquivo HTML que vamos criar
    return render(request, 'blog/lista_posts.html', {'posts': posts})