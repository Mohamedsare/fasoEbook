from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('connexion/', views.user_login, name='login'),
    path('inscription/', views.register, name='register'),
    path('deconnexion/', views.user_logout, name='logout'),
    path('profil/', views.profile, name='profile'),
]
