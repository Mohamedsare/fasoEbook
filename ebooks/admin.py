from django.contrib import admin
from .models import Ebook


@admin.register(Ebook)
class EbookAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour les ebooks.
    """
    list_display = ('title', 'price', 'pages', 'created_at')
    list_filter = ('created_at', 'price')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('title', 'slug', 'description')
        }),
        ('Détails', {
            'fields': ('price', 'pages', 'cover', 'file')
        }),
        ('Métadonnées', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
