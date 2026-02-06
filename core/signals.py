from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from ebooks.models import Ebook
from .models import NewsletterSubscriber


@receiver(post_save, sender=Ebook)
def notify_subscribers_new_ebook(sender, instance, created, **kwargs):
    """
    Signal pour envoyer un email aux abonnés quand un nouvel ebook est créé.
    """
    if created:
        # Récupérer tous les abonnés actifs
        subscribers = NewsletterSubscriber.objects.filter(is_active=True)
        
        if subscribers.exists():
            subject = f'Nouvel ebook disponible : {instance.title}'
            message = f"""
Bonjour,

Un nouvel ebook vient d'être publié sur fasoEbook :

📖 {instance.title}
💰 Prix : {instance.get_price_display()}

{instance.description[:200]}...

Découvrez-le dès maintenant : {settings.SITE_URL if hasattr(settings, 'SITE_URL') else 'http://127.0.0.1:8000'}/ebook/{instance.slug}/

Bonne lecture !
L'équipe fasoEbook
"""
            from_email = settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@fasoebook.com'
            
            # Envoyer l'email à tous les abonnés
            recipient_list = [subscriber.email for subscriber in subscribers]
            
            try:
                send_mail(
                    subject,
                    message,
                    from_email,
                    recipient_list,
                    fail_silently=False,
                )
            except Exception as e:
                # En développement, on peut logger l'erreur
                # En production, vous devriez utiliser un système de logging
                print(f"Erreur lors de l'envoi de l'email : {e}")
