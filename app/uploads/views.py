from django.http import HttpResponse


def home(request):
    return HttpResponse("Página uploads OK")


def upload_documento(request):
    return HttpResponse("Upload OK")