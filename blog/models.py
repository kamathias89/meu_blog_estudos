from django.db import models
from django.utils import timezone

class Post(models.Model):
    # O tema do seu estudo do dia (ex: "Aprendendo Models no Django")
    titulo = models.CharField(max_length=200)
    
    # O conteúdo detalhado do que você aprendeu
    conteudo = models.TextField()
    
    # Uma tag para você organizar seus estudos depois (ex: #Python, #CSS, #Git)
    categoria = models.CharField(max_length=50, default='Geral')
    
    # A data e hora em que você criou o post (pega o horário atual automaticamente)
    data_criacao = models.DateTimeField(default=timezone.now)
    
    # NOVO CAMPO OPCIONAL ADICIONADO AQUI:
    imagem = models.ImageField(upload_to='post_fotos/', null=True, blank=True)

    # Isso serve para o nome do post aparecer bonitinho no painel do Django
    def __str__(self):
        return self.titulo