"""
URL configuration for MonProjet project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from django.shortcuts import redirect
from django.conf import settings
from django.conf.urls.static import static
from MonAppli import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Redirection racine
    path('', lambda request: redirect('produit_list')),

    # Catégories
    path('categories/', views.categorie_list, name='categorie_list'),
    path('categories/ajouter/', views.categorie_add, name='categorie_add'),
    path('categories/modifier/<int:id>/', views.categorie_edit, name='categorie_edit'),
    path('categories/supprimer/<int:id>/', views.categorie_delete, name='categorie_delete'),

    # Produits
    path('produits/', views.produit_list, name='produit_list'),
    path('produits/ajouter/', views.produit_add, name='produit_add'),
    path('produits/modifier/<int:id>/', views.produit_edit, name='produit_edit'),
    path('produits/supprimer/<int:id>/', views.produit_delete, name='produit_delete'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
