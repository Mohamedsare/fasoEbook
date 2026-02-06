from django.db import models
from django.contrib.auth.models import User
from ebooks.models import Ebook


class Order(models.Model):
    """
    Modèle représentant une commande d'ebook.
    """
    PAYMENT_METHODS = [
        ("wave", "Wave"),
        ("orange_money", "Orange Money"),
        ("moov_money", "Moov Money"),
        ("cash", "Espèces"),
    ]
    
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Utilisateur"
    )
    ebook = models.ForeignKey(
        Ebook,
        on_delete=models.CASCADE,
        verbose_name="Ebook"
    )
    price = models.IntegerField(verbose_name="Prix payé (CFA)")
    payment_method = models.CharField(
        max_length=50,
        choices=PAYMENT_METHODS,
        verbose_name="Méthode de paiement"
    )
    is_paid = models.BooleanField(default=False, verbose_name="Payé")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    
    class Meta:
        verbose_name = "Commande"
        verbose_name_plural = "Commandes"
        ordering = ["-created_at"]
    
    def __str__(self):
        status = "Payé" if self.is_paid else "En attente"
        return f"Commande #{self.id} - {self.ebook.title} - {status}"
    
    def get_price_display(self):
        """Retourne le prix formaté avec le symbole CFA."""
        if self.price == 0:
            return "Gratuit"
        return f"{self.price:,} CFA"
