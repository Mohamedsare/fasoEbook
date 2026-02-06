from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse, Http404, FileResponse, HttpResponseForbidden
from django.views.decorators.clickjacking import xframe_options_exempt
from django.conf import settings
import os
from .models import Ebook, Category
from orders.models import Order


def shop(request):
    """
    Vue de la boutique - liste de tous les ebooks.
    """
    ebooks = Ebook.objects.all()
    context = {
        'ebooks': ebooks,
    }
    return render(request, 'shop.html', context)


def category(request, slug):
    """
    Vue pour afficher les ebooks d'une catégorie spécifique.
    """
    category = get_object_or_404(Category, slug=slug)
    ebooks = Ebook.objects.filter(category=category)
    
    context = {
        'category': category,
        'ebooks': ebooks,
    }
    return render(request, 'category.html', context)


def detail(request, slug):
    """
    Vue de détail d'un ebook.
    """
    ebook = get_object_or_404(Ebook, slug=slug)
    
    # Calculer si l'utilisateur peut lire l'ebook
    # Par défaut, l'utilisateur NE PEUT PAS lire
    can_read = False
    
    # Si l'ebook est gratuit (prix = 0), tout le monde peut le lire
    if ebook.price == 0:
        can_read = True
    else:
        # Pour les ebooks payants, l'utilisateur DOIT être authentifié ET avoir payé
        # Vérifier d'abord si l'utilisateur est authentifié
        if request.user.is_authenticated:
            # Vérifier STRICTEMENT si l'utilisateur a une commande payée pour cet ebook
            # On utilise exists() pour retourner True/False
            has_paid_order = Order.objects.filter(
                user=request.user,
                ebook=ebook,
                is_paid=True
            ).exists()
            
            # can_read est True SEULEMENT si une commande payée existe
            can_read = has_paid_order
        # Si l'utilisateur n'est pas authentifié, can_read reste False (défaut)
    
    context = {
        'ebook': ebook,
        'can_read': can_read,
    }
    return render(request, 'ebook_detail.html', context)


def search(request):
    """
    Vue de recherche d'ebooks.
    """
    query = request.GET.get('q', '').strip()
    ebooks = Ebook.objects.all()
    
    if query:
        ebooks = Ebook.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    
    context = {
        'ebooks': ebooks,
        'query': query,
    }
    return render(request, 'shop.html', context)


def search_api(request):
    """
    API de recherche asynchrone - retourne les résultats en JSON.
    """
    query = request.GET.get('q', '').strip()
    
    if not query or len(query) < 2:
        return JsonResponse({
            'ebooks': [],
            'count': 0
        })
    
    ebooks = Ebook.objects.filter(
        Q(title__icontains=query) | Q(description__icontains=query)
    )[:10]  # Limiter à 10 résultats pour la recherche rapide
    
    results = []
    for ebook in ebooks:
        results.append({
            'id': ebook.id,
            'title': ebook.title,
            'slug': ebook.slug,
            'price': ebook.get_price_display(),
            'pages': ebook.pages,
            'cover_url': ebook.cover.url if ebook.cover else '',
            'detail_url': ebook.get_absolute_url(),
        })
    
    return JsonResponse({
        'ebooks': results,
        'count': len(results),
        'query': query
    })


def can_read_ebook(user, ebook):
    """
    Vérifie si un utilisateur peut lire un ebook.
    Retourne True UNIQUEMENT si:
    - L'ebook est gratuit (prix = 0), OU
    - L'utilisateur est authentifié ET a une commande payée (is_paid=True) pour cet ebook
    
    Pour les ebooks payants, l'utilisateur DOIT avoir une commande payée.
    Aucune exception n'est autorisée.
    """
    # Si l'ebook est gratuit, tout le monde peut le lire
    if ebook.is_free():
        return True
    
    # Pour les ebooks payants, l'utilisateur DOIT être authentifié
    if not user or not hasattr(user, 'is_authenticated') or not user.is_authenticated:
        return False
    
    # Vérifier STRICTEMENT si l'utilisateur a une commande payée pour cet ebook
    # On vérifie explicitement que is_paid=True (pas de commande en attente)
    has_paid_order = Order.objects.filter(
        user=user,
        ebook=ebook,
        is_paid=True  # Seules les commandes payées donnent accès
    ).exists()
    
    # Retourner False si aucune commande payée n'existe
    return has_paid_order


def read(request, slug):
    """
    Vue de lecture d'un ebook.
    Affiche le lecteur PDF intégré si l'utilisateur a le droit de lire.
    """
    ebook = get_object_or_404(Ebook, slug=slug)
    
    # Vérifier que le fichier existe
    if not ebook.file:
        messages.error(request, 'Le fichier de cet ebook n\'est pas disponible.')
        return redirect('ebooks:detail', slug=ebook.slug)
    
    # Vérifier les permissions de lecture de manière stricte
    if not can_read_ebook(request.user, ebook):
        if ebook.is_free():
            messages.error(request, 'Une erreur est survenue lors de l\'accès à cet ebook.')
        else:
            if not request.user.is_authenticated:
                messages.warning(request, 'Vous devez être connecté et avoir acheté cet ebook pour pouvoir le lire.')
                return redirect('users:login')
            else:
                messages.warning(request, 'Vous devez acheter cet ebook pour pouvoir le lire. Veuillez procéder au paiement.')
        return redirect('ebooks:detail', slug=ebook.slug)
    
    # Récupérer la commande si l'ebook est payant
    order = None
    if not ebook.is_free() and request.user.is_authenticated:
        order = Order.objects.filter(
            user=request.user,
            ebook=ebook,
            is_paid=True
        ).first()
    
    context = {
        'ebook': ebook,
        'order': order,
    }
    return render(request, 'read.html', context)


@xframe_options_exempt
def read_pdf(request, slug):
    """
    Vue pour servir le PDF de manière sécurisée avec les bons headers pour l'affichage dans un iframe.
    Vérifie strictement que l'utilisateur a le droit de lire l'ebook.
    """
    ebook = get_object_or_404(Ebook, slug=slug)
    
    # Vérifier les permissions de lecture de manière stricte
    if not can_read_ebook(request.user, ebook):
        # Si l'ebook est payant et que l'utilisateur n'a pas payé, retourner 403
        if not ebook.is_free():
            if not request.user.is_authenticated:
                return HttpResponseForbidden("Vous devez être connecté pour accéder à ce fichier.")
            else:
                return HttpResponseForbidden("Vous devez acheter cet ebook pour pouvoir le lire.")
        else:
            return HttpResponseForbidden("Accès refusé à ce fichier.")
    
    # Vérifier que le fichier existe
    if not ebook.file:
        raise Http404("Le fichier n'existe pas.")
    
    file_path = ebook.file.path
    if not os.path.exists(file_path):
        raise Http404("Le fichier est introuvable.")
    
    # Servir le fichier avec les bons headers pour l'affichage dans un iframe
    file_handle = open(file_path, 'rb')
    response = FileResponse(
        file_handle,
        content_type='application/pdf'
    )
    # Headers pour permettre l'affichage dans un iframe/embed
    response['Content-Disposition'] = f'inline; filename="{ebook.slug}.pdf"'
    response['X-Content-Type-Options'] = 'nosniff'
    # Permettre l'affichage dans un iframe (pas de X-Frame-Options DENY)
    # Ne pas définir X-Frame-Options pour permettre l'affichage dans un iframe
    response['Accept-Ranges'] = 'bytes'
    # Cache control pour permettre le rechargement
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response
