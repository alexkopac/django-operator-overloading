from django.urls import path
from . import views

urlpatterns = [
    path('', views.oop_dashboard, name='dashboard'),
]