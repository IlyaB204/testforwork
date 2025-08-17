from django.shortcuts import render

def index(request):
    return render(request, 'index.html')


def About(request):
    return render(request, 'index.html')

def Contacts(request):
    return render(request, 'index.html')

def Phone(request):
    return render(request, 'index.html')

def Email(request):
    return render(request, 'index.html')

def Text(request):
    return render(request, 'index.html')
