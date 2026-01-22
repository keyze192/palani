from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('attractions/', views.dostoprimechatelnosti, name='attractions'),
    path('kultura/', views.kultura, name='kultura'),
    path('svyaz/', views.svyaz, name='svyaz'),
]