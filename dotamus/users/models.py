from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    bio = models.TextField(max_length=500, blank=True, verbose_name='Биография')
    favorite_hero = models.CharField(max_length=100, blank=True, verbose_name='Любимый герой')
    dota_experience = models.IntegerField(default=0, verbose_name='Опыт в Dota (лет)')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Аватар')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'

    def __str__(self):
        return f'Профиль {self.user.username}'

@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """Создает или обновляет профиль пользователя"""
    if created:
        Profile.objects.get_or_create(user=instance)
    else:
        # Убедимся, что профиль существует при обновлении пользователя
        Profile.objects.get_or_create(user=instance)
        instance.profile.save()