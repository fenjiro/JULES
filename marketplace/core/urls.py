from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('register/seller/', views.seller_registration, name='seller_registration'),
]
