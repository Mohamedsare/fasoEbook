from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour les commandes.
    Permet de valider manuellement les paiements Orange Money.
    """
    list_display = ('id', 'ebook', 'user', 'price', 'payment_method', 'is_paid', 'created_at', 'mark_as_paid_action')
    list_filter = ('is_paid', 'payment_method', 'created_at')
    search_fields = ('user__username', 'ebook__title', 'id')
    readonly_fields = ('created_at',)
    list_editable = ('is_paid',)  # Permet de changer is_paid directement depuis la liste
    
    fieldsets = (
        ('Commande', {
            'fields': ('user', 'ebook', 'price')
        }),
        ('Paiement', {
            'fields': ('payment_method', 'is_paid'),
            'description': 'Cochez "Payé" une fois que vous avez reçu le paiement Orange Money sur +226 64 71 20 44'
        }),
        ('Métadonnées', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        """Rendre certains champs en lecture seule lors de l'édition."""
        if obj:  # Si on édite une commande existante
            return self.readonly_fields + ('user', 'ebook', 'price', 'payment_method')
        return self.readonly_fields
    
    def mark_as_paid_action(self, obj):
        """Affiche un indicateur visuel pour les commandes non payées."""
        if not obj.is_paid:
            return '<span style="color: red; font-weight: bold;">⚠️ En attente</span>'
        return '<span style="color: green; font-weight: bold;">✓ Payé</span>'
    mark_as_paid_action.short_description = 'Statut'
    mark_as_paid_action.allow_tags = True