from django.contrib import admin
from .models import Post

# Faz o seu modelo de Post aparecer no painel do administrador
admin.site.register(Post)