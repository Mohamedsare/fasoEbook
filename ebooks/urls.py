from django.urls import path
from . import views

app_name = 'ebooks'

urlpatterns = [
    path('boutique/', views.shop, name='shop'),
    path('recherche/', views.search, name='search'),
    path('api/recherche/', views.search_api, name='search_api'),
    path('ebook/<slug:slug>/', views.detail, name='detail'),
]
