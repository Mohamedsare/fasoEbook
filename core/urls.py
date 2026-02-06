from django.urls import path, re_path
from django.views.generic import TemplateView
from django.http import HttpResponse
from django.conf import settings
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('faq/', views.faq, name='faq'),
    path('temoignage/', views.submit_testimonial, name='submit_testimonial'),
    path('newsletter/abonner/', views.subscribe_newsletter, name='subscribe_newsletter'),
    # Intercepter les requêtes vers les fichiers PDF dans media pour vérifier les permissions
    re_path(r'^media/ebooks/files/.*\.pdf$', views.serve_media_pdf, name='serve_media_pdf'),
    # SEO: robots.txt et sitemap.xml
    path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type='text/plain'), name='robots'),
    path('sitemap.xml', views.sitemap, name='sitemap'),
]
