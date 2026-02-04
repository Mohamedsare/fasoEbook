from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages


def register(request):
    """
    Vue d'inscription.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Compte créé avec succès pour {username} !')
            # Connecter automatiquement l'utilisateur
            login(request, user)
            return redirect('core:home')
    else:
        form = UserCreationForm()
    
    return render(request, 'register.html', {'form': form})


def user_login(request):
    """
    Vue de connexion.
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Bienvenue, {username} !')
            # Rediriger vers la page d'origine ou la home
            next_url = request.GET.get('next', 'core:home')
            return redirect(next_url)
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    
    return render(request, 'login.html')


def user_logout(request):
    """
    Vue de déconnexion.
    """
    from django.contrib.auth import logout
    logout(request)
    messages.success(request, 'Vous avez été déconnecté avec succès.')
    return redirect('core:home')


@login_required
def profile(request):
    """
    Vue du profil utilisateur.
    """
    return render(request, 'profile.html', {'user': request.user})
