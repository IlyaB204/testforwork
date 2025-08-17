
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name = 'home'),
    path('about/', views.About, name='about'),
    path('contacts/', views.Contacts, name='contacts'),
    path('phone/', views.Phone, name='phone'),
    path('email/', views.Email, name='email'),
    path('text/', views.Text, name='text'),
]
