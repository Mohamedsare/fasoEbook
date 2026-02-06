from django.urls import path
from . import views

app_name = 'ebooks'

urlpatterns = [
    path('boutique/', views.shop, name='shop'),
    path('categorie/<slug:slug>/', views.category, name='category'),
    path('recherche/', views.search, name='search'),
    path('api/recherche/', views.search_api, name='search_api'),
    path('ebook/<slug:slug>/', views.detail, name='detail'),
    path('ebook/<slug:slug>/lire/', views.read, name='read'),
    path('ebook/<slug:slug>/pdf/', views.read_pdf, name='read_pdf'),
]
