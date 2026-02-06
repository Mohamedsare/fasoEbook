"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    # Core URLs (home, contact, faq) - doivent être en premier
    path("", include("core.urls")),
    # Autres URLs
    path("", include("ebooks.urls")),
    path("", include("orders.urls")),
    path("", include("users.urls")),
]

# Servir les fichiers média en développement
# ATTENTION: Les fichiers PDF sont servis via une vue sécurisée dans core.urls
# pour vérifier les permissions avant de servir le fichier
if settings.DEBUG:
    # Servir les fichiers média sauf les PDFs (qui sont gérés par core.views.serve_media_pdf)
    from django.views.static import serve
    from django.urls import re_path
    
    # Servir les fichiers non-PDF directement
    urlpatterns += [
        re_path(r'^media/(?P<path>.*\.(?!pdf$)[^.]+)$', serve, {'document_root': settings.MEDIA_ROOT}),
    ]
