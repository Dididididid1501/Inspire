from django.urls import path
from . import views

app_name = 'pins'

urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.pin_create, name='pin_create'),
]