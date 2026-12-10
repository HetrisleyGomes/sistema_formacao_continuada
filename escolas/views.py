from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q

from usuarios.decorators import gestor_ou_administrador_required
from .models import Escola
from .forms import EscolaForm

@gestor_ou_administrador_required
def listar_escolas(request):
    pesquisa = request.GET.get("pesquisar", "").strip()
    escolas = Escola.objects.all().order_by("nome")

    if pesquisa:
        escolas = escolas.filter(
            Q(nome__icontains = pesquisa) |
            Q(codigo_inep__icontains = pesquisa)
        )

    return render(request, "escolas/listar.html", {
        "escolas": escolas,
        "pesquisa": pesquisa,
    })

@gestor_ou_administrador_required
def cadastrar_escola(request):
    if request.method == "POST":
        form = EscolaForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Escola cadastrada com sucesso")
            return redirect("escolas:listar")
    else:
        form = EscolaForm()

    return render(request, "escolas/formulario.html", {
        "form": form,
        "titulo": "Cadastrar escola",
    })

@gestor_ou_administrador_required
def editar_escola(request, pk):
    escola = get_object_or_404(Escola, pk=pk)

    if request.method == "POST":
        form = EscolaForm(request.POST, instance=escola)

        if form.is_valid():
            form.save()
            messages.success(request, "Escola atualizada com sucesso!")
            return redirect("escolas:listar")

    else:
        form = EscolaForm(instance=escola)

    return render(request, "escolas/formulario.html", {
        "form": form,
        "titulo": "Editar escola",
        "escola": escola,
    }) 