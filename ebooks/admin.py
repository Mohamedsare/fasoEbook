from django.contrib import admin
from .models import Ebook, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour les catégories.
    """
    list_display = ('name', 'slug', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Informations', {
            'fields': ('name', 'slug', 'description', 'icon')
        }),
        ('Métadonnées', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Ebook)
class EbookAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour les ebooks.
    """
    list_display = ('title', 'price', 'get_price_display_admin', 'pages', 'category', 'created_at')
    list_filter = ('created_at', 'category', 'price')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at',)
    list_editable = ('price',)  # Permet de modifier le prix directement depuis la liste
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('title', 'slug', 'description', 'category')
        }),
        ('Détails', {
            'fields': ('price', 'pages', 'cover', 'file'),
            'description': 'Pour un ebook gratuit, mettez 0 dans le champ Prix. Pour un ebook payant, entrez le montant en CFA.'
        }),
        ('Métadonnées', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def get_price_display_admin(self, obj):
        """Affiche le prix formaté dans la liste admin."""
        if obj.price == 0:
            return "🆓 Gratuit"
        return f"{obj.price:,} CFA"
    get_price_display_admin.short_description = 'Prix'
    get_price_display_admin.admin_order_field = 'price'