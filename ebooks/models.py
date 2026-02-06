from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    """
    Modèle représentant une catégorie d'ebooks.
    """
    name = models.CharField(max_length=100, unique=True, verbose_name="Nom")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="Slug")
    description = models.TextField(blank=True, verbose_name="Description")
    icon = models.CharField(
        max_length=50,
        blank=True,
        help_text="Nom de l'icône Font Awesome (ex: fa-book)",
        verbose_name="Icône"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        """Génère automatiquement le slug à partir du nom si non fourni."""
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        """Retourne l'URL de la catégorie."""
        return reverse("ebooks:category", kwargs={"slug": self.slug})


class Ebook(models.Model):
    """
    Modèle représentant un ebook disponible à la vente.
    """
    title = models.CharField(max_length=200, verbose_name="Titre")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="Slug")
    description = models.TextField(verbose_name="Description")
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ebooks",
        verbose_name="Catégorie"
    )
    price = models.IntegerField(
        verbose_name="Prix (CFA)",
        help_text="Mettez 0 pour un ebook gratuit, ou un montant en CFA pour un ebook payant.",
        default=0
    )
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
        if self.price == 0:
            return "Gratuit"
        return f"{self.price:,} CFA"
    
    def is_free(self):
        """Vérifie si l'ebook est gratuit (prix = 0)."""
        return self.price == 0