from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, FileResponse, JsonResponse
from django.conf import settings
from django.views.decorators.http import require_POST
import os
import json
from ebooks.models import Ebook
from .models import Order


@login_required
def checkout(request, slug):
    """
    Vue de checkout - choix du moyen de paiement.
    """
    ebook = get_object_or_404(Ebook, slug=slug)
    
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        
        if not payment_method:
            messages.error(request, 'Veuillez sélectionner un moyen de paiement.')
            return render(request, 'checkout.html', {'ebook': ebook})
        
        # Créer la commande
        order = Order.objects.create(
            user=request.user,
            ebook=ebook,
            price=ebook.price,
            payment_method=payment_method,
            is_paid=True  # En développement, on simule le paiement
        )
        
        messages.success(request, 'Commande créée avec succès !')
        return redirect('orders:success', order_id=order.id)
    
    context = {
        'ebook': ebook,
    }
    return render(request, 'checkout.html', context)


@login_required
def success(request, order_id):
    """
    Vue de confirmation de commande.
    """
    order = get_object_or_404(Order, id=order_id, user=request.user)
    context = {
        'order': order,
    }
    return render(request, 'success.html', context)


@login_required
def download(request, order_id):
    """
    Vue de téléchargement sécurisé de l'ebook.
    Vérifie que l'utilisateur a bien payé avant de permettre le téléchargement.
    """
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # Vérifier que la commande est payée
    if not order.is_paid:
        messages.error(request, 'Cette commande n\'est pas encore payée.')
        return redirect('orders:my_orders')
    
    # Vérifier que le fichier existe
    if not order.ebook.file:
        messages.error(request, 'Le fichier de cet ebook n\'est pas disponible.')
        return redirect('orders:my_orders')
    
    file_path = order.ebook.file.path
    if not os.path.exists(file_path):
        messages.error(request, 'Le fichier de cet ebook est introuvable.')
        return redirect('orders:my_orders')
    
    # Retourner le fichier en téléchargement
    file_handle = open(file_path, 'rb')
    response = FileResponse(
        file_handle,
        content_type='application/pdf'
    )
    response['Content-Disposition'] = f'attachment; filename="{order.ebook.slug}.pdf"'
    return response


@login_required
def my_orders(request):
    """
    Vue de la liste des commandes de l'utilisateur.
    """
    orders = Order.objects.filter(user=request.user)
    context = {
        'orders': orders,
    }
    return render(request, 'my_orders.html', context)


def get_cart(request):
    """
    Récupère le panier depuis la session.
    """
    cart = request.session.get('cart', {})
    return cart


def cart_count(request):
    """
    Retourne le nombre d'items dans le panier.
    """
    cart = get_cart(request)
    return sum(item.get('quantity', 1) for item in cart.values())


def add_to_cart(request, ebook_id):
    """
    Ajoute un ebook au panier (session).
    """
    ebook = get_object_or_404(Ebook, id=ebook_id)
    cart = get_cart(request)
    
    ebook_slug = ebook.slug
    if ebook_slug in cart:
        cart[ebook_slug]['quantity'] += 1
    else:
        cart[ebook_slug] = {
            'id': ebook.id,
            'title': ebook.title,
            'price': ebook.price,
            'cover': ebook.cover.url if ebook.cover else '',
            'slug': ebook.slug,
            'quantity': 1,
        }
    
    request.session['cart'] = cart
    request.session.modified = True
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': cart_count(request),
            'message': f'{ebook.title} ajouté au panier'
        })
    
    messages.success(request, f'{ebook.title} a été ajouté au panier.')
    return redirect('orders:cart')


def remove_from_cart(request, ebook_slug):
    """
    Retire un ebook du panier.
    """
    cart = get_cart(request)
    
    if ebook_slug in cart:
        del cart[ebook_slug]
        request.session['cart'] = cart
        request.session.modified = True
        messages.success(request, 'Article retiré du panier.')
    
    return redirect('orders:cart')


def cart(request):
    """
    Vue du panier.
    """
    cart = get_cart(request)
    cart_items = []
    total = 0
    
    for slug, item in cart.items():
        try:
            ebook = Ebook.objects.get(slug=slug)
            item['ebook'] = ebook
            item['subtotal'] = item['price'] * item['quantity']
            total += item['subtotal']
            cart_items.append(item)
        except Ebook.DoesNotExist:
            # Si l'ebook n'existe plus, on le retire du panier
            del cart[slug]
            request.session['cart'] = cart
            request.session.modified = True
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'cart.html', context)


def clear_cart(request):
    """
    Vide le panier.
    """
    request.session['cart'] = {}
    request.session.modified = True
    messages.success(request, 'Panier vidé.')
    return redirect('orders:cart')


@login_required
def checkout_cart(request):
    """
    Vue de checkout pour tout le panier.
    """
    cart = get_cart(request)
    
    if not cart:
        messages.error(request, 'Votre panier est vide.')
        return redirect('orders:cart')
    
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        
        if not payment_method:
            messages.error(request, 'Veuillez sélectionner un moyen de paiement.')
            return redirect('orders:checkout_cart')
        
        # Créer une commande pour chaque ebook du panier
        orders_created = []
        for slug, item in cart.items():
            try:
                ebook = Ebook.objects.get(slug=slug)
                order = Order.objects.create(
                    user=request.user,
                    ebook=ebook,
                    price=item['price'],
                    payment_method=payment_method,
                    is_paid=True  # En développement, on simule le paiement
                )
                orders_created.append(order)
            except Ebook.DoesNotExist:
                continue
        
        # Vider le panier après commande
        request.session['cart'] = {}
        request.session.modified = True
        
        if orders_created:
            messages.success(request, f'{len(orders_created)} commande(s) créée(s) avec succès !')
            # Rediriger vers la première commande
            return redirect('orders:success', order_id=orders_created[0].id)
        else:
            messages.error(request, 'Aucune commande n\'a pu être créée.')
            return redirect('orders:cart')
    
    # Afficher le formulaire de checkout
    cart_items = []
    total = 0
    
    for slug, item in cart.items():
        try:
            ebook = Ebook.objects.get(slug=slug)
            item['ebook'] = ebook
            item['subtotal'] = item['price'] * item['quantity']
            total += item['subtotal']
            cart_items.append(item)
        except Ebook.DoesNotExist:
            continue
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'checkout_cart.html', context)
