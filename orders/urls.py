from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('panier/', views.cart, name='cart'),
    path('panier/ajouter/<int:ebook_id>/', views.add_to_cart, name='add_to_cart'),
    path('panier/retirer/<slug:ebook_slug>/', views.remove_from_cart, name='remove_from_cart'),
    path('panier/vider/', views.clear_cart, name='clear_cart'),
    path('checkout/<slug:slug>/', views.checkout, name='checkout'),
    path('checkout-panier/', views.checkout_cart, name='checkout_cart'),
    path('success/<int:order_id>/', views.success, name='success'),
    path('download/<int:order_id>/', views.download, name='download'),
    path('telecharger-gratuit/<int:ebook_id>/', views.download_free, name='download_free'),
    path('mes-commandes/', views.my_orders, name='my_orders'),
]
