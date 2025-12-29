from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),
    path('profile/', views.profile, name='profile'),
    path('follow/<int:user_id>/', views.follow_toggle, name='follow_toggle'),
    path('subscribe/<int:user_id>/', views.subscribe_toggle, name='subscribe_toggle'),
    
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('claim/', views.claim_coins, name='claim_coins'),
]