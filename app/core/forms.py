from django import forms
from .models import Pessoa
import re

class PessoaForm(forms.ModelForm):
class PessoaForm(forms.ModelForm):
    class Meta:
        model = Pessoa
        fields = "__all__"