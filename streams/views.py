from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView
from django.views.generic.edit import FormMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse
from django.db.models import Q
from django import forms
from .models import Stream, ChatMessage, Category
from .forms import StreamForm

# Список стримов
class HomeView(ListView):
    model = Stream
    template_name = 'core/home.html'
    context_object_name = 'streams'
    ordering = ['-is_live', '-created_at']

# Обзор категорий
class BrowseView(ListView):
    model = Category
    template_name = 'streams/browse.html'
    context_object_name = 'categories'
    ordering = ['name']

# Страница категории
class CategoryDetailView(DetailView):
    model = Category
    template_name = 'streams/category_detail.html'
    context_object_name = 'category'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['streams'] = Stream.objects.filter(category=self.object, is_live=True)
        return context

# Поиск
class SearchView(ListView):
    model = Stream
    template_name = 'streams/search_results.html'
    context_object_name = 'streams'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return Stream.objects.filter(
                Q(title__icontains=query) | 
                Q(streamer__username__icontains=query) |
                Q(tags__name__icontains=query)
            ).distinct()
        return Stream.objects.none()

# Создание стрима
class StreamCreateView(LoginRequiredMixin, CreateView):
    model = Stream
    form_class = StreamForm
    template_name = 'streams/create_stream.html'
    
    def form_valid(self, form):
        form.instance.streamer = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return f'/stream/{self.object.id}/'

# Страница стрима (Детали + Чат)
class StreamDetailView(FormMixin, DetailView):
    model = Stream
    template_name = 'streams/stream_detail.html'
    context_object_name = 'stream'
    form_class = forms.Form

    def get_success_url(self):
        return reverse('stream_detail', kwargs={'pk': self.object.pk})

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
            
        self.object = self.get_object()
        message_text = request.POST.get('message_text')
        
        # Логика донатов (если текст начинается с DONATE)
        if message_text:
            ChatMessage.objects.create(
                user=request.user,
                stream=self.object,
                text=message_text
            )
            
        return self.form_valid(None)

    def form_valid(self, form):
        return redirect(self.get_success_url())

# НОВАЯ ФУНКЦИЯ: Остановка стрима
def stop_stream(request, pk):
    stream = get_object_or_404(Stream, pk=pk)
    # Проверка: только владелец может стопнуть
    if request.user == stream.streamer:
        stream.is_live = False
        stream.save()
    return redirect('stream_detail', pk=pk)