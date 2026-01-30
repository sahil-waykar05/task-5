from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, sahil! This is the Polls App!")