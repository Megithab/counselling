from django.urls import path
from . import views

app_name = 'counselling'
urlpatterns = [
    path('', views.home, name='home'),
    path('list/', views.list_data, name='list'),
]