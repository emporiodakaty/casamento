from django.contrib import admin
from .models import Confirmacao, Localizacao, ItemLuaDeMel, VideoConvite, PaginaInicial


@admin.register(Confirmacao)
class ConfirmacaoAdmin(admin.ModelAdmin):
    list_display = ("nome", "confirmou", "localizacao", "criado_em")
    list_filter = ("confirmou", "criado_em")
    search_fields = ("nome", "localizacao")
    ordering = ("-criado_em",)


@admin.register(Localizacao)
class LocalizacaoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "endereco", "cidade", "estado")
    search_fields = ("titulo", "cidade", "estado")


@admin.register(ItemLuaDeMel)
class ItemLuaDeMelAdmin(admin.ModelAdmin):
    list_display = ("titulo", "preco", "foi_comprado", "ordem")
    list_filter = ("foi_comprado",)
    ordering = ("ordem", "titulo")
    search_fields = ("titulo", "descricao")


@admin.register(VideoConvite)
class VideoConviteAdmin(admin.ModelAdmin):
    list_display = ("titulo", "url", "autoplay", "criado_em")
    list_filter = ("autoplay", "criado_em")
    search_fields = ("titulo",)


@admin.register(PaginaInicial)
class PaginaInicialAdmin(admin.ModelAdmin):
    list_display = ("nomes", "data", "horario")
    search_fields = ("nomes", "frase")
