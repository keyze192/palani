from django.shortcuts import render

def index(request):
    """Главная страница"""
    return render(request, 'gorod/index.html')

def dostoprimechatelnosti(request):
    """Достопримечательности"""
    return render(request, 'gorod/dostoprimechatelnosti.html')

def kultura(request):
    """Культура и традиции"""
    return render(request, 'gorod/kultura.html')

def svyaz(request):
    """Контакты"""
    return render(request, 'gorod/svyaz.html')