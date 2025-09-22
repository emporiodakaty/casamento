from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("confirmar/", views.confirmar_presenca, name="confirmar"),
    path("localizacao/", views.localizacao, name="localizacao"),
    path("lua-de-mel/", views.lua_de_mel, name="lua_de_mel"),
    path("lua-de-mel/<int:pk>/", views.lua_item, name="lua_item"),
    path("video/", views.video, name="video"),
    path("painel/", views.painel_admin, name="painel_admin"),
]
