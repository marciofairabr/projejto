from django.shortcuts import render
from .forms import PessoaForm
from django.http import JsonResponse

def health(request):

    return JsonResponse({
        "status": "ok"
    })
    
