from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, EmailValidator


class Testimonial(models.Model):
    """
    Modèle pour les témoignages des clients.
    """
    name = models.CharField(max_length=100, verbose_name="Nom")
    location = models.CharField(max_length=100, verbose_name="Localisation", blank=True)
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True, verbose_name="Photo")
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        default=5,
        verbose_name="Note"
    )
    text = models.TextField(verbose_name="Témoignage")
    is_approved = models.BooleanField(default=False, verbose_name="Approuvé")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    
    class Meta:
        verbose_name = "Témoignage"
        verbose_name_plural = "Témoignages"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.rating}/5"


class NewsletterSubscriber(models.Model):
    """
    Modèle pour les abonnés à la newsletter.
    """
    email = models.EmailField(
        unique=True,
        verbose_name="Email",
        validators=[EmailValidator()]
    )
    subscribed_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'abonnement")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    
    class Meta:
        verbose_name = "Abonné à la newsletter"
        verbose_name_plural = "Abonnés à la newsletter"
        ordering = ['-subscribed_at']
    
    def __str__(self):
        return self.email


class HeroImage(models.Model):
    """
    Modèle pour les images du carrousel hero.
    """
    image = models.ImageField(upload_to='hero/', verbose_name="Image")
    title = models.CharField(max_length=200, blank=True, verbose_name="Titre (optionnel)")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    order = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    
    class Meta:
        verbose_name = "Image Hero"
        verbose_name_plural = "Images Hero"
        ordering = ['order', '-created_at']
    
    def __str__(self):
        return self.title or f"Image Hero #{self.id}"
