from django.urls import path
from . import views

urlpatterns = [
    # Adicionamos a rota da página inicial aqui:
    path('', views.lista_posts, name='lista_posts'),
]