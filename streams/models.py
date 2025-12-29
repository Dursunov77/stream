from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

# 1. Модель Категории (Игры)
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название игры/раздела")
    slug = models.SlugField(unique=True, verbose_name="URL метка (например, dota-2)")
    icon = models.ImageField(upload_to='category_icons/', verbose_name="Обложка категории")

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

# 2. Модель Тега
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="Название тега")
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

# 3. Модель Стрима (Обновленная)
class Stream(models.Model):
    streamer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='streams')
    title = models.CharField(max_length=100, verbose_name="Название стрима")
    image = models.ImageField(upload_to='stream_previews/', verbose_name="Превью (обложка)")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    # СВЯЗЬ: Один стрим - Одна категория
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='streams', verbose_name="Категория")
    
    # СВЯЗЬ: Один стрим - Много тегов
    tags = models.ManyToManyField(Tag, blank=True, related_name='streams', verbose_name="Теги")
    
    video_url = models.URLField(blank=True, verbose_name="Embed ссылка")
    is_live = models.BooleanField(default=True, verbose_name="В эфире")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.streamer.username}: {self.title}"

class ChatMessage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    stream = models.ForeignKey(Stream, on_delete=models.CASCADE, related_name='messages')
    text = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)