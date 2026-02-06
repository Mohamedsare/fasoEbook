from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import Http404, FileResponse, HttpResponseForbidden, JsonResponse, HttpResponse
from django.views.decorators.http import require_POST
from django.conf import settings
from django.views.decorators.clickjacking import xframe_options_exempt
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.utils import timezone
import os
from ebooks.models import Ebook, Category
from orders.models import Order
from .models import Testimonial, NewsletterSubscriber, HeroImage


def home(request):
    """
    Vue de la page d'accueil.
    """
    # Récupérer tous les ebooks populaires (les plus récents)
    popular_ebooks = Ebook.objects.all()[:8]
    
    # Récupérer toutes les catégories
    categories = Category.objects.all()
    
    # Récupérer les images hero actives
    hero_images = HeroImage.objects.filter(is_active=True).order_by('order')
    
    # Récupérer les témoignages approuvés
    testimonials = Testimonial.objects.filter(is_approved=True).order_by('-created_at')[:10]
    
    # Quelques FAQs pour la section d'accueil
    faqs = [
        {
            'question': 'Comment puis-je acheter un ebook ?',
            'answer': 'Vous pouvez parcourir notre boutique, ajouter les ebooks à votre panier et procéder au paiement via les moyens de paiement disponibles.'
        },
        {
            'question': 'Les ebooks sont-ils disponibles en téléchargement ?',
            'answer': 'Oui, une fois votre achat effectué, vous pouvez télécharger l\'ebook immédiatement depuis votre compte.'
        },
        {
            'question': 'Quels moyens de paiement acceptez-vous ?',
            'answer': 'Nous acceptons Wave, Orange Money, Moov Money et les paiements en espèces.'
        },
        {
            'question': 'Puis-je lire les ebooks en ligne ?',
            'answer': 'Oui, vous pouvez lire les ebooks directement sur notre plateforme après achat ou s\'ils sont gratuits.'
        },
    ]
    
    context = {
        'popular_ebooks': popular_ebooks,
        'categories': categories,
        'hero_images': hero_images,
        'testimonials': testimonials,
        'faqs': faqs,
    }
    return render(request, 'home.html', context)


def contact(request):
    """
    Vue de la page de contact.
    """
    return render(request, 'contact.html')


def faq(request):
    """
    Vue de la page FAQ.
    """
    # Liste complète des FAQs
    faqs = [
        {
            'question': 'Comment puis-je acheter un ebook ?',
            'answer': 'Vous pouvez parcourir notre boutique, ajouter les ebooks à votre panier et procéder au paiement via les moyens de paiement disponibles.'
        },
        {
            'question': 'Les ebooks sont-ils disponibles en téléchargement ?',
            'answer': 'Oui, une fois votre achat effectué, vous pouvez télécharger l\'ebook immédiatement depuis votre compte.'
        },
        {
            'question': 'Quels moyens de paiement acceptez-vous ?',
            'answer': 'Nous acceptons Wave, Orange Money, Moov Money et les paiements en espèces.'
        },
        {
            'question': 'Puis-je lire les ebooks en ligne ?',
            'answer': 'Oui, vous pouvez lire les ebooks directement sur notre plateforme après achat ou s\'ils sont gratuits.'
        },
        {
            'question': 'Que faire si j\'ai un problème avec mon téléchargement ?',
            'answer': 'Contactez-nous via la page de contact et nous vous aiderons à résoudre le problème.'
        },
    ]
    
    context = {
        'faqs': faqs,
    }
    return render(request, 'faq.html', context)


@require_POST
def submit_testimonial(request):
    """
    Vue pour soumettre un témoignage.
    """
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    rating = request.POST.get('rating', '5')
    comment = request.POST.get('comment', '').strip()
    photo = request.FILES.get('photo')
    
    if not name or not comment:
        messages.error(request, 'Veuillez remplir tous les champs obligatoires.')
        return redirect('core:home')
    
    try:
        rating = int(rating)
        if rating < 1 or rating > 5:
            rating = 5
    except (ValueError, TypeError):
        rating = 5
    
    testimonial = Testimonial.objects.create(
        name=name,
        email=email if email else None,
        rating=rating,
        comment=comment,
        photo=photo,
        is_approved=False  # Nécessite approbation admin
    )
    
    messages.success(request, 'Merci pour votre témoignage ! Il sera publié après validation.')
    return redirect('core:home')


@require_POST
def subscribe_newsletter(request):
    """
    Vue pour s'abonner à la newsletter.
    """
    email = request.POST.get('email', '').strip()
    
    if not email:
        messages.error(request, 'Veuillez entrer une adresse email valide.')
        return JsonResponse({'success': False, 'message': 'Email requis'})
    
    try:
        validate_email(email)
    except ValidationError:
        messages.error(request, 'Adresse email invalide.')
        return JsonResponse({'success': False, 'message': 'Email invalide'})
    
    # Vérifier si l'email existe déjà
    subscriber, created = NewsletterSubscriber.objects.get_or_create(
        email=email,
        defaults={'is_active': True}
    )
    
    if not created:
        # Si l'email existe déjà, réactiver l'abonnement
        subscriber.is_active = True
        subscriber.save()
        messages.info(request, 'Vous êtes déjà abonné à notre newsletter.')
    else:
        messages.success(request, 'Merci pour votre abonnement à notre newsletter !')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'message': 'Abonnement réussi'})
    
    return redirect('core:home')


def can_read_ebook(user, ebook):
    """
    Vérifie si un utilisateur peut lire un ebook.
    """
    if ebook.is_free():
        return True
    
    if not user or not hasattr(user, 'is_authenticated') or not user.is_authenticated:
        return False
    
    return Order.objects.filter(
        user=user,
        ebook=ebook,
        is_paid=True
    ).exists()


@xframe_options_exempt
def serve_media_pdf(request, path):
    """
    Vue sécurisée pour servir les fichiers PDF depuis le dossier media.
    Vérifie les permissions avant de servir le fichier.
    """
    # Construire le chemin complet du fichier
    file_path = os.path.join(settings.MEDIA_ROOT, path)
    
    # Vérifier que le fichier existe
    if not os.path.exists(file_path):
        raise Http404("Le fichier n'existe pas.")
    
    # Vérifier que c'est un fichier PDF
    if not file_path.lower().endswith('.pdf'):
        raise Http404("Type de fichier non autorisé.")
    
    # Extraire le nom du fichier et trouver l'ebook correspondant
    filename = os.path.basename(file_path)
    
    # Chercher l'ebook par le nom du fichier dans le chemin
    # Le chemin devrait être quelque chose comme: ebooks/files/nom-du-fichier.pdf
    if 'ebooks/files/' in path:
        # Extraire le nom du fichier sans extension
        ebook_filename = filename.replace('.pdf', '')
        
        # Chercher l'ebook par le slug ou le nom du fichier
        # On essaie d'abord par le slug (qui correspond souvent au nom du fichier)
        try:
            ebook = Ebook.objects.get(slug=ebook_filename)
        except Ebook.DoesNotExist:
            # Si pas trouvé par slug, chercher par le nom du fichier complet
            try:
                ebook = Ebook.objects.get(file__icontains=filename)
            except (Ebook.DoesNotExist, Ebook.MultipleObjectsReturned):
                # Si toujours pas trouvé, chercher tous les ebooks et vérifier le chemin
                ebooks = Ebook.objects.filter(file__isnull=False)
                ebook = None
                for e in ebooks:
                    if e.file and e.file.name in path:
                        ebook = e
                        break
                
                if not ebook:
                    raise Http404("Ebook introuvable.")
        
        # Vérifier les permissions
        if not can_read_ebook(request.user, ebook):
            if not ebook.is_free():
                if not request.user.is_authenticated:
                    return HttpResponseForbidden("Vous devez être connecté pour accéder à ce fichier.")
                else:
                    return HttpResponseForbidden("Vous devez acheter cet ebook pour pouvoir le lire.")
            else:
                return HttpResponseForbidden("Accès refusé à ce fichier.")
    
    # Servir le fichier
    file_handle = open(file_path, 'rb')
    response = FileResponse(
        file_handle,
        content_type='application/pdf'
    )
    response['Content-Disposition'] = f'inline; filename="{filename}"'
    response['X-Content-Type-Options'] = 'nosniff'
    response['Accept-Ranges'] = 'bytes'
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


def sitemap(request):
    """
    Génère un sitemap.xml dynamique pour le SEO.
    Inclut toutes les pages importantes du site.
    """
    urls = []
    base_url = request.build_absolute_uri('/')[:-1]  # Enlever le slash final
    
    # Page d'accueil (priorité maximale)
    urls.append({
        'loc': base_url,
        'changefreq': 'daily',
        'priority': '1.0',
        'lastmod': timezone.now().strftime('%Y-%m-%d')
    })
    
    # Boutique (priorité élevée)
    try:
        urls.append({
            'loc': base_url + reverse('ebooks:shop'),
            'changefreq': 'daily',
            'priority': '0.9',
            'lastmod': timezone.now().strftime('%Y-%m-%d')
        })
    except:
        pass
    
    # Tous les ebooks (priorité élevée pour le SEO)
    try:
        ebooks = Ebook.objects.all()
        for ebook in ebooks:
            lastmod = timezone.now().strftime('%Y-%m-%d')
            if hasattr(ebook, 'created_at') and ebook.created_at:
                lastmod = ebook.created_at.strftime('%Y-%m-%d')
            
            urls.append({
                'loc': base_url + ebook.get_absolute_url(),
                'changefreq': 'weekly',
                'priority': '0.8',
                'lastmod': lastmod
            })
    except Exception as e:
        pass
    
    # Toutes les catégories (priorité moyenne-élevée)
    try:
        categories = Category.objects.all()
        for category in categories:
            lastmod = timezone.now().strftime('%Y-%m-%d')
            if hasattr(category, 'created_at') and category.created_at:
                lastmod = category.created_at.strftime('%Y-%m-%d')
            
            urls.append({
                'loc': base_url + category.get_absolute_url(),
                'changefreq': 'weekly',
                'priority': '0.7',
                'lastmod': lastmod
            })
    except Exception as e:
        pass
    
    # Pages statiques importantes
    try:
        urls.append({
            'loc': base_url + reverse('core:contact'),
            'changefreq': 'monthly',
            'priority': '0.6',
            'lastmod': timezone.now().strftime('%Y-%m-%d')
        })
    except:
        pass
    
    try:
        urls.append({
            'loc': base_url + reverse('core:faq'),
            'changefreq': 'monthly',
            'priority': '0.6',
            'lastmod': timezone.now().strftime('%Y-%m-%d')
        })
    except:
        pass
    
    # Générer le XML selon le standard sitemap.org
    sitemap_xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    sitemap_xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
    sitemap_xml += '        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"\n'
    sitemap_xml += '        xsi:schemaLocation="http://www.sitemaps.org/schemas/sitemap/0.9\n'
    sitemap_xml += '        http://www.sitemaps.org/schemas/sitemap/0.9/sitemap.xsd">\n'
    
    for url in urls:
        sitemap_xml += '  <url>\n'
        sitemap_xml += f'    <loc>{url["loc"]}</loc>\n'
        sitemap_xml += f'    <changefreq>{url["changefreq"]}</changefreq>\n'
        sitemap_xml += f'    <priority>{url["priority"]}</priority>\n'
        sitemap_xml += f'    <lastmod>{url["lastmod"]}</lastmod>\n'
        sitemap_xml += '  </url>\n'
    
    sitemap_xml += '</urlset>'
    
    return HttpResponse(sitemap_xml, content_type='application/xml; charset=utf-8')
