from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import JsonResponse
from .models import Ebook


def shop(request):
    """
    Vue de la boutique - liste de tous les ebooks.
    """
    ebooks = Ebook.objects.all()
    context = {
        'ebooks': ebooks,
    }
    return render(request, 'shop.html', context)


def detail(request, slug):
    """
    Vue de détail d'un ebook.
    """
    ebook = get_object_or_404(Ebook, slug=slug)
    context = {
        'ebook': ebook,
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
