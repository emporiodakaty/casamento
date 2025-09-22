from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum
from .models import PaginaInicial, Confirmacao, Localizacao, ItemLuaDeMel, VideoConvite
from .forms import ConfirmacaoForm

PIX_KEY = "SUA-CHAVE-PIX-AQUI"  # troque pela sua chave PIX


def index(request):
    pagina = PaginaInicial.objects.first()
    return render(request, "casamento/index.html", {"pagina": pagina})


def confirmar_presenca(request):
    pagina = PaginaInicial.objects.first()
    if request.method == "POST":
        form = ConfirmacaoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Obrigado! Sua confirmação foi registrada ✅")
            return redirect("index")
    else:
        form = ConfirmacaoForm()
    return render(request, "casamento/confirmar_presenca.html", {"form": form, "pagina": pagina})


def localizacao(request):
    pagina = PaginaInicial.objects.first()
    locais = Localizacao.objects.all()
    return render(request, "casamento/localizacao.html", {"locais": locais, "pagina": pagina})


def video(request):
    pagina = PaginaInicial.objects.first()
    videos = VideoConvite.objects.all()
    return render(request, "casamento/video.html", {"videos": videos, "pagina": pagina})


def lua_de_mel(request):
    pagina = PaginaInicial.objects.first()
    items = ItemLuaDeMel.objects.all().order_by("ordem")
    return render(request, "casamento/lua_de_mel.html", {"items": items, "pagina": pagina})


def lua_item(request, pk):
    pagina = PaginaInicial.objects.first()
    item = get_object_or_404(ItemLuaDeMel, pk=pk)
    return render(request, "casamento/lua_item.html", {"item": item, "pagina": pagina, "pix_key": PIX_KEY})


def painel_admin(request):
    pagina = PaginaInicial.objects.first()
    confirmacoes = Confirmacao.objects.all().order_by("-criado_em")
    itens = ItemLuaDeMel.objects.all().order_by("ordem")

    total_confirmados = confirmacoes.filter(confirmou=True).count()
    total_nao_confirmados = confirmacoes.filter(confirmou=False).count()
    total_contribuicoes = itens.filter(foi_comprado=True).aggregate(total=Sum("preco"))["total"] or 0
    total_itens_comprados = itens.filter(foi_comprado=True).count()

    return render(request, "casamento/painel_admin.html", {
        "pagina": pagina,
        "confirmacoes": confirmacoes,
        "itens": itens,
        "total_confirmados": total_confirmados,
        "total_nao_confirmados": total_nao_confirmados,
        "total_contribuicoes": total_contribuicoes,
        "total_itens_comprados": total_itens_comprados,
    })
