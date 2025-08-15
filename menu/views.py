from django.shortcuts import render

def index(request):
    return render(request, 'index.html')


def About(request):
    return render(request, 'index.html')
