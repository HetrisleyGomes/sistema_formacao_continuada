from django.urls import path
from . import views

app_name = "escolas"

urlpatterns = [
    path("", views.listar_escolas, name="listar"),
    path("cadastrar/", views.cadastrar_escola, name="cadastrar"),
    path("editar/<int:pk>", views.editar_escola, name="editar"),
]