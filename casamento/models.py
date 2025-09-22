from django.db import models

class PaginaInicial(models.Model):
    foto_casal = models.ImageField(upload_to="casal/", blank=True, null=True)
    imagem_envelope = models.ImageField(upload_to="envelopes/", blank=True, null=True)
    selo = models.ImageField(upload_to="selos/", blank=True, null=True)
    botao1 = models.ImageField(upload_to="botoes/", blank=True, null=True)
    botao2 = models.ImageField(upload_to="botoes/", blank=True, null=True)
    botao3 = models.ImageField(upload_to="botoes/", blank=True, null=True)
    nomes = models.CharField(max_length=200, blank=True, null=True)
    frase = models.CharField(max_length=255, blank=True, null=True)
    data = models.DateField(blank=True, null=True)
    horario = models.TimeField(blank=True, null=True)

    def __str__(self):
        return self.nomes or "Página Inicial"


class Confirmacao(models.Model):
    nome = models.CharField(max_length=150)
    confirmou = models.BooleanField(default=False)
    localizacao = models.CharField(max_length=150, blank=True, null=True)
    observacoes = models.TextField(blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome} - {'Sim' if self.confirmou else 'Não'}"


class Localizacao(models.Model):
    titulo = models.CharField(max_length=150)
    endereco = models.CharField(max_length=255)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=50)
    link_maps = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.titulo


class ItemLuaDeMel(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    imagem = models.ImageField(upload_to="lua_de_mel/", blank=True, null=True)
    ordem = models.PositiveIntegerField(default=0)
    foi_comprado = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.titulo} - R$ {self.preco}"


class VideoConvite(models.Model):
    titulo = models.CharField(max_length=150)
    url = models.URLField()
    autoplay = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
