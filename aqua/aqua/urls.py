from django.contrib import admin
from django.urls import path
from aquaapp import views

urlpatterns = [
    path('list/', views.user, name='list'),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
]