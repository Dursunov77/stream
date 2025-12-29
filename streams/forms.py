from django import forms
from .models import Stream, Category, Tag
from users.forms import StyleFormMixin 

class StreamForm(StyleFormMixin, forms.ModelForm):
    # Делаем красивые виджеты для выбора
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(), 
        empty_label="Выберите игру...",
        widget=forms.Select(attrs={'class': 'bg-flux-900 border border-gray-700 text-white rounded p-2'})
    )
    
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'accent-flux-500'}),
        required=False
    )

    class Meta:
        model = Stream
        fields = ['title', 'category', 'tags', 'description', 'image', 'video_url']