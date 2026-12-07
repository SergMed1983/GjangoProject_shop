from django.http import HttpResponse

def index(request):
    return HttpResponse("Привет, мир! Это моя первая страница на Django.")
