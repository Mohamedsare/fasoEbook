from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Ebook(models.Model):
    """
    Modèle représentant un ebook disponible à la vente.
    """
    title = models.CharField(max_length=200, verbose_name="Titre")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="Slug")
    description = models.TextField(verbose_name="Description")
    price = models.IntegerField(verbose_name="Prix (CFA)")
    cover = models.ImageField(upload_to="ebooks/covers/", verbose_name="Couverture")
    file = models.FileField(upload_to="ebooks/files/", verbose_name="Fichier PDF")
    pages = models.IntegerField(verbose_name="Nombre de pages")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    
    class Meta:
        verbose_name = "Ebook"
        verbose_name_plural = "Ebooks"
        ordering = ["-created_at"]
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        """Génère automatiquement le slug à partir du titre si non fourni."""
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        """Retourne l'URL de détail de l'ebook."""
        return reverse("ebooks:detail", kwargs={"slug": self.slug})
    
    def get_price_display(self):
        """Retourne le prix formaté avec le symbole CFA."""
        return f"{self.price:,} CFA"
