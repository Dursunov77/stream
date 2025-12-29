from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required 
from .forms import UserRegisterForm, UserLoginForm, ProfileUpdateForm
from .models import User
from django.db.models import Count

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})

class CustomLoginView(LoginView):
    form_class = UserLoginForm
    template_name = 'users/login.html'

@login_required
def profile(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile') 
    else:
        form = ProfileUpdateForm(instance=request.user)
    
    return render(request, 'users/profile.html', {'form': form})

@login_required
def follow_toggle(request, user_id):
    user_to_follow = get_object_or_404(User, id=user_id)
    if request.user != user_to_follow:
        if request.user in user_to_follow.followers.all():
            user_to_follow.followers.remove(request.user)
        else:
            user_to_follow.followers.add(request.user)
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def subscribe_toggle(request, user_id):
    user_to_sub = get_object_or_404(User, id=user_id)
    if request.user != user_to_sub:
        if request.user in user_to_sub.subscribers.all():
            user_to_sub.subscribers.remove(request.user)
        else:
            user_to_sub.subscribers.add(request.user)
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def claim_coins(request):
    request.user.balance += 50
    request.user.save()
    return redirect(request.META.get('HTTP_REFERER', 'home'))

def leaderboard(request):
    top_streamers = User.objects.annotate(num_followers=Count('followers')).order_by('-num_followers')[:5]
    rich_users = User.objects.order_by('-balance')[:5]
    
    return render(request, 'users/leaderboard.html', {
        'top_streamers': top_streamers,
        'rich_users': rich_users
    })