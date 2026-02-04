from django.shortcuts import render
from ebooks.models import Ebook


def home(request):
    """
    Vue de la page d'accueil.
    Affiche les ebooks populaires (les 6 plus récents).
    """
    popular_ebooks = Ebook.objects.all()[:6]
    context = {
        'popular_ebooks': popular_ebooks,
    }
    return render(request, 'home.html', context)
