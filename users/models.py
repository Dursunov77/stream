from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Аватар')
    bio = models.TextField(max_length=500, blank=True, verbose_name='О себе')
    is_streamer = models.BooleanField(default=False, verbose_name='Стример?')
    
    followers = models.ManyToManyField('self', symmetrical=False, related_name='following', blank=True)
    subscribers = models.ManyToManyField('self', symmetrical=False, related_name='subscribed_to', blank=True)
    
    balance = models.IntegerField(default=100, verbose_name="Flux Coins")

    def __str__(self):
        return self.username
    
    def follower_count(self):
        return self.followers.count()