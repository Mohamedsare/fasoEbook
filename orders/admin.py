from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour les commandes.
    """
    list_display = ('id', 'ebook', 'user', 'price', 'payment_method', 'is_paid', 'created_at')
    list_filter = ('is_paid', 'payment_method', 'created_at')
    search_fields = ('user__username', 'ebook__title', 'id')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Commande', {
            'fields': ('user', 'ebook', 'price')
        }),
        ('Paiement', {
            'fields': ('payment_method', 'is_paid')
        }),
        ('Métadonnées', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        """Rendre certains champs en lecture seule lors de l'édition."""
        if obj:  # Si on édite une commande existante
            return self.readonly_fields + ('user', 'ebook', 'price')
        return self.readonly_fields
