from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from django.db.models import Q
from .models import Categorie, Produit
from .forms import CategorieForm, ProduitForm

# --- VUES PRODUITS ---

def produit_list(request):
    """
    Affiche la liste paginée des produits.
    Permet de filtrer spécifiquement par nom de produit OU par catégorie.
    """
    query = request.GET.get('q', '')
    search_type = request.GET.get('type', 'all')
    produits_list = Produit.objects.all()

    if query:
        if search_type == 'nom':
            produits_list = produits_list.filter(nom__icontains=query)
        elif search_type == 'categorie':
            produits_list = produits_list.filter(categorie__nom__icontains=query)
        else:
            # Recherche globale par défaut
            produits_list = produits_list.filter(
                Q(nom__icontains=query) | Q(categorie__nom__icontains=query)
            )

    paginator = Paginator(produits_list, 5) 
    page_number = request.GET.get('page')
    produits = paginator.get_page(page_number)
    
    context = {
        'produits': produits,
        'total_pages': paginator.num_pages,
        'current_page': produits.number,
        'query': query,
        'search_type': search_type,
    }
    return render(request, 'MonAppli/produits/list.html', context)

def produit_add(request):
    """
    Ajout rapide d'un produit avec création automatique de catégorie si nécessaire.
    Supporte l'upload d'images.
    """
    if request.method == 'POST':
        # Extraction manuelle des données (Logique demandée par l'utilisateur)
        nom_p = request.POST.get('nomP')
        prix = request.POST.get('prix')
        desc_p = request.POST.get('descriptionP')
        nom_c = request.POST.get('nomC')
        desc_c = request.POST.get('descriptionC')
        image = request.FILES.get('image')

        if nom_p and nom_c:
            # Récupère ou crée la catégorie
            categorie_obj, _ = Categorie.objects.get_or_create(
                nom=nom_c, 
                defaults={'description': desc_c}
            )

            # Crée le produit
            Produit.objects.create(
                nom=nom_p,
                prix=prix or 0,
                description=desc_p,
                image=image,
                categorie=categorie_obj
            )
            messages.success(request, f'Le produit "{nom_p}" a été ajouté avec succès !')
        else:
            messages.error(request, 'Erreur : Le nom du produit et de la catégorie sont obligatoires.')
        
        return redirect('produit_list')
    
    return redirect('produit_list') # Redirection si accès direct GET

def produit_edit(request, id):
    """
    Modification d'un produit existant via ModelForm.
    """
    produit = get_object_or_404(Produit, id=id)
    if request.method == 'POST':
        form = ProduitForm(request.POST, request.FILES, instance=produit)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produit mis à jour.')
            return redirect('produit_list')
    else:
        form = ProduitForm(instance=produit)
    
    return render(request, 'MonAppli/produits/form.html', {
        'form': form, 
        'title': f'Modifier : {produit.nom}'
    })

def produit_delete(request, id):
    """
    Suppression d'un produit avec confirmation.
    """
    produit = get_object_or_404(Produit, id=id)
    if request.method == 'POST':
        produit.delete()
        messages.success(request, 'Produit supprimé.')
        return redirect('produit_list')
    return render(request, 'MonAppli/confirm_delete.html', {'object': produit, 'type': 'Produit'})


# --- VUES CATEGORIES ---

def categorie_list(request):
    """
    Affiche la liste complète des catégories.
    """
    categories = Categorie.objects.all()
    return render(request, 'MonAppli/categories/list.html', {'categories': categories})

def categorie_add(request):
    """
    Ajout d'une catégorie via ModelForm.
    """
    if request.method == 'POST':
        form = CategorieForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie créée.')
            return redirect('categorie_list')
    else:
        form = CategorieForm()
    return render(request, 'MonAppli/categories/form.html', {'form': form, 'title': 'Nouvelle Catégorie'})

def categorie_edit(request, id):
    """
    Modification d'une catégorie existante via ModelForm.
    """
    categorie = get_object_or_404(Categorie, id=id)
    if request.method == 'POST':
        form = CategorieForm(request.POST, instance=categorie)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie mise à jour.')
            return redirect('categorie_list')
    else:
        form = CategorieForm(instance=categorie)
    return render(request, 'MonAppli/categories/form.html', {
        'form': form, 
        'title': f'Modifier : {categorie.nom}'
    })

def categorie_delete(request, id):
    """
    Suppression d'une catégorie avec confirmation.
    """
    categorie = get_object_or_404(Categorie, id=id)
    if request.method == 'POST':
        categorie.delete()
        messages.success(request, 'Catégorie supprimée.')
        return redirect('categorie_list')
    return render(request, 'MonAppli/confirm_delete.html', {'object': categorie, 'type': 'Catégorie'})
