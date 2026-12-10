from django import forms
from .models import Escola

class EscolaForm(forms.ModelForm):
    class Meta:
        model = Escola
        fields = [
            "nome", "codigo_inep", "ativa",
        ]
        labels = {
            "nome": "Nome da escola",
            "codigo_inep": "Código INEP",
            "ativa": "Escola ativa",
        }
        widgets = {
            "nome": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Digite o nome da escola",
            }),
            "codigo_inep": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Digite o código INEP",
                "maxlength": "8",
            }),
            "ativa": forms.CheckboxInput(attrs={
                "class": "form-checkbox",
            }),
        }