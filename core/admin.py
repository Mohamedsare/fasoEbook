from django.contrib import admin
from .models import Testimonial, NewsletterSubscriber, HeroImage


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'rating', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'rating', 'created_at')
    search_fields = ('name', 'location', 'text')
    list_editable = ('is_approved',)
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Informations', {
            'fields': ('name', 'location', 'rating')
        }),
        ('Témoignage', {
            'fields': ('text',)
        }),
        ('Modération', {
            'fields': ('is_approved', 'created_at')
        }),
    )


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'is_active', 'subscribed_at')
    list_filter = ('is_active', 'subscribed_at')
    search_fields = ('email',)
    list_editable = ('is_active',)
    readonly_fields = ('subscribed_at',)
    fieldsets = (
        ('Informations', {
            'fields': ('email', 'is_active', 'subscribed_at')
        }),
    )


@admin.register(HeroImage)
class HeroImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'order', 'created_at')
    list_filter = ('is_active', 'created_at')
    list_editable = ('is_active', 'order')
    search_fields = ('title',)
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Image', {
            'fields': ('image', 'title')
        }),
        ('Paramètres', {
            'fields': ('is_active', 'order', 'created_at')
        }),
    )
