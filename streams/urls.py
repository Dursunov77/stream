from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.StreamCreateView.as_view(), name='create_stream'),
    path('<int:pk>/', views.StreamDetailView.as_view(), name='stream_detail'),
    path('browse/', views.BrowseView.as_view(), name='browse'),
    path('category/<slug:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('search/', views.SearchView.as_view(), name='search'),
    
    # Новый путь для остановки
    path('stop/<int:pk>/', views.stop_stream, name='stop_stream'),
]