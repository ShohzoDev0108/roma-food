from django.urls import path
from . import views

app_name = 'restaurant'

urlpatterns = [
    path('', views.home, name='home'),
    path('til/<str:lang_code>/', views.set_language, name='set_language'),
]