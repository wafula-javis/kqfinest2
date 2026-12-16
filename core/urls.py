from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/quote/', views.submit_quote, name='submit_quote'),
]